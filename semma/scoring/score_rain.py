"""Score new days with the SEMMA rain model (notebook step 6, "Scoring and Deployment").

Usage (from the repository root or anywhere):
    python semma/scoring/score_rain.py INPUT.csv OUTPUT.csv [--cutoff 0.32] [--withhold-low]

What is predicted: more than 1 mm of rain in the 24 h from 9 am today to 9 am tomorrow. The deployed model is the
MORNING model: it uses only what is known by 9 am (the 24 h to 9 am and the 9 am readings), so it can be run each
morning, before the window it predicts.

INPUT.csv holds one row per station and day in the raw weatherAUS format (Date, Location, MinTemp, Rainfall,
Evaporation, WindDir9am, WindSpeed9am, Humidity9am, Pressure9am, Cloud9am, Temp9am, RainToday; other columns are
ignored). Missing values are allowed. A station the model has never seen is scored with the "unknown station" code.

Daily use: send YESTERDAY'S AND TODAY'S rows for each station. A Rainfall or Evaporation reading whose previous day
is not in the file is treated as unknown, because after a gap it may be a total for several days (notebook section
"Missing data and outliers"). Such rows are still scored, but with less information; they are marked
previous_day_in_file = 0, warning_confidence = "low", and counted in a warning.

OUTPUT.csv gets Date, Location, rain_probability (the model's probability), rain_warning (1 if the probability is
at or above the cutoff), previous_day_in_file and warning_confidence. The default cutoff issues as many warnings as the rule "rain
tomorrow if it rained today" did on the 2015 validation year (notebook section "Model comparison"); --cutoff
overrides it (model_meta.json also lists the KS cutoff, which catches more rain with more false alarms).
--withhold-low leaves rain_warning blank on rows with warning_confidence = "low" (no previous day in the file),
whose probabilities run high.
"""
import argparse
import hashlib
import json
import sys
import warnings
from pathlib import Path

import joblib
import pandas as pd
import sklearn

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))  # semma_prep.py lives next to the notebook
import semma_prep as sp  # noqa: E402

REQUIRED = ["Date", "Location", "MinTemp", "Rainfall", "Evaporation", "WindDir9am", "WindSpeed9am", "Humidity9am",
            "Pressure9am", "Cloud9am", "Temp9am", "RainToday"]
# add_features expects the full raw schema; these afternoon and end-of-day columns are not used by the morning model.
UNUSED = ["MaxTemp", "Sunshine", "WindGustDir", "WindGustSpeed", "WindDir3pm", "WindSpeed3pm", "Humidity3pm",
          "Pressure3pm", "Cloud3pm", "Temp3pm"]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def score(raw, cutoff=None, withhold_low=False):
    meta = json.loads((HERE / "model_meta.json").read_text())
    if sha256(HERE.parent / "semma_prep.py") != meta["semma_prep_sha256"]:
        raise RuntimeError("semma_prep.py differs from the version the model was trained with")
    if sha256(HERE / "rain_model.joblib") != meta["model_sha256"]:
        raise RuntimeError("rain_model.joblib differs from the model described in model_meta.json")
    if sklearn.__version__ != meta["versions"]["scikit_learn"]:
        warnings.warn(f"scikit-learn {sklearn.__version__} differs from {meta['versions']['scikit_learn']} used in training")
    missing = [c for c in REQUIRED if c not in raw.columns]
    if missing:
        raise ValueError(f"input is missing columns: {missing}")
    model = joblib.load(HERE / "rain_model.joblib")
    full = raw.reindex(columns=sorted(set(raw.columns) | set(UNUSED))).assign(Date=lambda d: pd.to_datetime(d["Date"]))
    d = sp.add_features(sp.mark_accumulations(full))
    has_previous = (d.sort_values(["Location", "Date"]).groupby("Location")["Date"].diff() == pd.Timedelta(days=1)).reindex(d.index)
    if (~has_previous).any():
        warnings.warn(f"{int((~has_previous).sum())} of {len(d)} rows have no previous day in the file: their Rainfall, "
                      "Evaporation and RainToday are treated as unknown. Include yesterday's rows for full accuracy.")
    p = model.predict_proba(d[sp.MORNING + ["Location"]])[:, 1]
    cut = meta["cutoff"] if cutoff is None else cutoff
    return pd.DataFrame({"Date": d["Date"].dt.date, "Location": d["Location"], "rain_probability": p,
                         "rain_warning": (p >= cut).astype(int), "previous_day_in_file": has_previous.astype(int),
                         # without yesterday's row the rainfall input is lost and probabilities run high (notebook "Limitations")
                         "warning_confidence": has_previous.map({True: "normal", False: "low"})}).assign(
        rain_warning=lambda o: o["rain_warning"].where(~(withhold_low & (o["warning_confidence"] == "low"))).astype("Int64"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input"); ap.add_argument("output")
    ap.add_argument("--cutoff", type=float, default=None, help="warning cutoff (default: the one in model_meta.json)")
    ap.add_argument("--withhold-low", action="store_true", help="no warning for rows without their previous day")
    args = ap.parse_args()
    out = score(pd.read_csv(args.input), args.cutoff, args.withhold_low)
    out.to_csv(args.output, index=False)
    print(f"Scored {len(out)} station-days; {out['rain_warning'].sum()} rain warnings -> {args.output}")
