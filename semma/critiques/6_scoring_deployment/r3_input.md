## 6. Scoring and Deployment

*SAS EM nodes: Score, Score Code Export*

SEMMA ends with Assess. SAS Enterprise Miner then exports the scoring code, and this step does the same. The fitted champion is saved, and a small script scores new days.

### 6.1 Export scoring pipeline

**Expected output:** the saved preprocessing + model pipeline.

```python
import json, joblib, sklearn, platform
OUT = Path("scoring")
OUT.mkdir(exist_ok=True)
joblib.dump(morning_final, OUT / "rain_model.joblib", compress=3)
meta = {"model": f"morning model: boosting leaves={morning_spec[0]} trees={morning_spec[1]} on inputs known by 9 am",
        "deployed_fit": "refit on all station-days Nov 2007 - Dec 2015 (training + validation); the 2016-17 test period was kept out so that it tests this exact model",
        "cutoff": round(CUTOFF, 4), "cutoff_rule": "maximises KS on the 2015 validation year (equal weight on the miss rate and the false-alarm rate)",
        "cutoff_same_volume_as_persistence": round(SAME_VOLUME, 4),
        "target": "more than 1 mm of rain in the 24 h from 9 am today to 9 am tomorrow; all inputs are known by 9 am today",
        "inputs": sp.MORNING + ["Location"],
        "test_auc": round(roc_auc_score(y_test, p_test_morning), 4),
        "test_mean_predicted_vs_actual": [round(float(p_test_morning.mean()), 3), round(float(y_test.mean()), 3)],
        "semma_prep_sha256": hashlib.sha256(Path("semma_prep.py").read_bytes()).hexdigest(),
        "versions": {"python": platform.python_version(), "scikit_learn": sklearn.__version__, "numpy": np.__version__,
                     "pandas": pd.__version__, "joblib": joblib.__version__}}
(OUT / "model_meta.json").write_text(json.dumps(meta, indent=2))
same = np.allclose(joblib.load(OUT / "rain_model.joblib").predict_proba(test[sp.MORNING + ["Location"]])[:, 1], p_test_morning)
print(f"Saved {OUT / 'rain_model.joblib'} ({(OUT / 'rain_model.joblib').stat().st_size / 1e6:.1f} MB); "
      f"reloads with identical predictions on all {len(test):,} test rows: {same}")
assert same
```

Output:
```text
Saved scoring/rain_model.joblib (0.5 MB); reloads with identical predictions on all 25,974 test rows: True
```

**Export: the morning model.** It is the deployed model because it can be run each morning before the window it predicts (1.1). The pipeline, preparation plus model, is saved to `scoring/rain_model.joblib` (0.5 MB). It reloads with identical predictions on all 25,974 test rows.

- **Which fit is deployed.** The fit on 2008–2015 (training + validation; the same window everywhere). The 2016–17 test period was kept out on purpose, so that it tests *exactly* the deployed model. A further refit including 2016–17 would be untested, and is the first step of the next retraining cycle.
- **What `model_meta.json` records:**
  - the inputs, the target definition and both cutoffs (KS, and persistence's volume), with how they were set;
  - the test AUC and calibration;
  - a SHA-256 fingerprint of `semma_prep.py`, plus the Python, scikit-learn, numpy, pandas and joblib versions.

  The scoring script **checks the fingerprint and refuses to run** with changed preparation code. It warns if the scikit-learn version differs.

This is the equivalent of SAS's Score Code Export node. There, SAS emits the scoring code; here, the scoring code is `semma_prep.py` plus the saved pipeline (preparation steps and model together).

### 6.2 Score new observations

**Expected output:** a scoring script and example output.

```python
script = OUT / "score_rain.py"
if not script.exists():
    urllib.request.urlretrieve(f"{REPO_RAW}/semma/scoring/score_rain.py", script)
print(script.read_text())
```

Output:
```text
"""Score new days with the SEMMA rain model (notebook step 6).

Usage (from the repository root or anywhere):
    python semma/scoring/score_rain.py INPUT.csv OUTPUT.csv

The deployed model is the MORNING model: it uses only what is known by 9 am (the 24 h to 9 am and the
9 am readings), so it can be run each morning before the window it predicts: more than 1 mm of rain in the
24 h from 9 am today to 9 am tomorrow.

INPUT.csv holds one row per station and day in the raw weatherAUS format (Date, Location, MinTemp, Rainfall,
Evaporation, WindDir9am, WindSpeed9am, Humidity9am, Pressure9am, Cloud9am, Temp9am, RainToday; other columns are
ignored). Include the previous day for each station if you can: a Rainfall or Evaporation reading that doesn't
follow a recorded day is treated as unknown (a possible multi-day total, notebook 2.4). Missing values are allowed.
A station the model has never seen is scored with the "unknown station" code.

OUTPUT.csv gets Date, Location, rain_probability (the model's probability) and rain_warning (1 if the probability
is at or above the cutoff chosen in the notebook, 5.1).
"""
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


def score(raw):
    meta = json.loads((HERE / "model_meta.json").read_text())
    prep_hash = hashlib.sha256((HERE.parent / "semma_prep.py").read_bytes()).hexdigest()
    if prep_hash != meta["semma_prep_sha256"]:
        raise RuntimeError("semma_prep.py differs from the version the model was trained with")
    if sklearn.__version__ != meta["versions"]["scikit_learn"]:
        warnings.warn(f"scikit-learn {sklearn.__version__} differs from {meta['versions']['scikit_learn']} used in training")
    missing = [c for c in REQUIRED if c not in raw.columns]
    if missing:
        raise ValueError(f"input is missing columns: {missing}")
    model = joblib.load(HERE / "rain_model.joblib")
    full = raw.reindex(columns=sorted(set(raw.columns) | {"MaxTemp", "Sunshine", "WindGustDir", "WindGustSpeed", "WindDir3pm",
                                                          "WindSpeed3pm", "Humidity3pm", "Pressure3pm", "Cloud3pm", "Temp3pm"}))
    d = sp.add_features(sp.mark_accumulations(full.assign(Date=pd.to_datetime(full["Date"]))))
    p = model.predict_proba(d[sp.MORNING + ["Location"]])[:, 1]
    return pd.DataFrame({"Date": d["Date"].dt.date, "Location": d["Location"], "rain_probability": p,
                         "rain_warning": (p >= meta["cutoff"]).astype(int)})


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    out = score(pd.read_csv(sys.argv[1]))
    out.to_csv(sys.argv[2], index=False)
    print(f"Scored {len(out)} station-days; {out['rain_warning'].sum()} rain warnings -> {sys.argv[2]}")
```

```python
# Example: the last 3 days in the data for four stations, in the raw format the Bureau publishes.
import subprocess, sys
example = df[df["Location"].isin(["Sydney", "Melbourne", "Perth", "Darwin"])].sort_values("Date").groupby("Location").tail(3)
example.drop(columns=["RainTomorrow"]).to_csv(OUT / "example_input.csv", index=False)
run = subprocess.run([sys.executable, str(script), str(OUT / "example_input.csv"), str(OUT / "example_output.csv")], capture_output=True, text=True)
print(run.stdout or run.stderr)
scored = pd.read_csv(OUT / "example_output.csv", parse_dates=["Date"])
ref = sp.add_features(sp.mark_accumulations(example))
ref = ref.assign(p=morning_final.predict_proba(ref[sp.MORNING + ["Location"]])[:, 1])
merged = scored.merge(ref[["Date", "Location", "p", "RainToday", "RainTomorrow"]], on=["Date", "Location"])
print("Script matches the notebook (matched on date and station):", np.allclose(merged["rain_probability"], merged["p"], atol=1e-9))
merged = merged.assign(persistence_warning=(merged["RainToday"] == "Yes").astype(int)).drop(columns="p").sort_values(["Date", "Location"])
known = merged["RainTomorrow"].notna()
rained = merged["RainTomorrow"] == "Yes"
for who, w in [("model", merged["rain_warning"] == 1), ("persistence", merged["persistence_warning"] == 1)]:
    print(f"{who}: hits {int((w & rained).sum())}, false alarms {int((w & ~rained & known).sum())}, misses {int((~w & rained).sum())}")
display(merged)

# Robustness: an unseen station, and a row with several gaps and no previous day.
odd = example.tail(2).copy()
odd.iloc[0, odd.columns.get_loc("Location")] = "NewStation"
odd.iloc[1, [odd.columns.get_loc(c) for c in ["Humidity9am", "Pressure9am", "Cloud9am"]]] = np.nan
odd.drop(columns=["RainTomorrow"]).to_csv(OUT / "odd_input.csv", index=False)
print(subprocess.run([sys.executable, str(script), str(OUT / "odd_input.csv"), str(OUT / "odd_output.csv")], capture_output=True, text=True).stdout)
pd.read_csv(OUT / "odd_output.csv")
```

Output:
```text
Scored 12 station-days; 4 rain warnings -> scoring/example_output.csv

Script matches the notebook (matched on date and station): True
model: hits 2, false alarms 2, misses 0
persistence: hits 0, false alarms 1, misses 2
```

Output:
```text
         Date   Location  rain_probability  rain_warning RainToday RainTomorrow  persistence_warning
1  2017-06-23     Darwin          0.022439             0       NaN           No                    0
0  2017-06-23  Melbourne          0.255794             1       NaN          Yes                    0
3  2017-06-23      Perth          0.464663             1       NaN           No                    0
2  2017-06-23     Sydney          0.506771             1       NaN           No                    0
5  2017-06-24     Darwin          0.030571             0        No           No                    0
6  2017-06-24  Melbourne          0.145161             0       Yes           No                    1
4  2017-06-24      Perth          0.022151             0        No           No                    0
7  2017-06-24     Sydney          0.100145             0        No           No                    0
11 2017-06-25     Darwin          0.015691             0        No          NaN                    0
10 2017-06-25  Melbourne          0.411832             1        No          Yes                    0
9  2017-06-25      Perth          0.012856             0        No           No                    0
8  2017-06-25     Sydney          0.082248             0        No           No                    0
```

Output:
```text
Scored 2 station-days; 1 rain warnings -> scoring/odd_output.csv
```

Output:
```text
         Date    Location  rain_probability  rain_warning
0  2017-06-25  NewStation          0.347621             1
1  2017-06-25      Darwin          0.068916             0
```

**Scoring new days.** `scoring/score_rain.py` (printed above) reads station observations in the Bureau's raw format, available each morning, and writes the rain probability and a yes/no warning. The *cutoff* is the probability at or above which a warning is issued.

```
python semma/scoring/score_rain.py today.csv predictions.csv
```

**Input rules:**

- It needs the 9 am columns and stops with a message if one is missing.
- Missing values are allowed.
- Include the previous day where possible, so multi-day totals can be spotted.
- An unseen station still gets a score. The second example shows a new station name, and a row with three gaps and no previous day, both scored.

**The example** scores the last three days in the data for Sydney, Melbourne, Perth and Darwin, and matches the notebook (checked on date and station). On these 12 rows:

| | Hits | False alarms | Misses |
|---|---|---|---|
| Model | 2 | 2 | 0 |
| Persistence | 0 | 1 | 2 |

That shows the mechanics only. The real comparison is the test-period table in 5.4. Darwin's last row (25 June) has no recorded outcome, which is the real use case: scoring a day whose tomorrow is unknown.

**Use and upkeep.**

- The default warning uses the cutoff that matches persistence's volume (0.33). Use 0.165 to catch most rain, or 0.5 for few false alarms.
- Each season, re-check AUC, calibration and the share of days flagged on newly arrived days, because the KS cutoff drifted between 2015 and 2016–17 (5.4).
- Refit once a year, or sooner if the AUC drops by more than 0.02.
