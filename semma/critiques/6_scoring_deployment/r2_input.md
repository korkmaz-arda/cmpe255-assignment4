## 6. Scoring and Deployment

*SAS EM nodes: Score, Score Code Export*

SEMMA ends with Assess. SAS Enterprise Miner then exports the scoring code, and this step does the same. The fitted champion is saved, and a small script scores new days.

### 6.1 Export scoring pipeline

**Expected output:** the saved preprocessing + model pipeline.

```python
import json, joblib, sklearn, platform
OUT = Path("scoring")
OUT.mkdir(exist_ok=True)
joblib.dump(champion, OUT / "rain_model.joblib", compress=3)
meta = {"model": CHAMPION,
        "deployed_fit": "refit on all station-days Nov 2007 - Dec 2015 (training + validation); the 2016-17 test period was kept out so that it tests this exact model",
        "cutoff": round(CUTOFF, 4), "cutoff_rule": "maximises KS on the 2015 validation year (equal weight on the miss rate and the false-alarm rate)",
        "target": "more than 1 mm of rain in the 24 h from 9 am today to 9 am tomorrow; inputs include 3 pm readings",
        "test_auc": round(roc_auc_score(y_test, p_test), 4), "test_mean_predicted_vs_actual": [round(float(p_test.mean()), 3), round(float(y_test.mean()), 3)],
        "semma_prep_sha256": hashlib.sha256(Path("semma_prep.py").read_bytes()).hexdigest(),
        "versions": {"python": platform.python_version(), "scikit_learn": sklearn.__version__, "numpy": np.__version__,
                     "pandas": pd.__version__, "joblib": joblib.__version__}}
(OUT / "model_meta.json").write_text(json.dumps(meta, indent=2))
same = np.allclose(joblib.load(OUT / "rain_model.joblib").predict_proba(test[INPUTS])[:, 1], p_test)
print(f"Saved {OUT / 'rain_model.joblib'} ({(OUT / 'rain_model.joblib').stat().st_size / 1e6:.1f} MB); "
      f"reloads with identical predictions on all {len(test):,} test rows: {same}")
assert same
```

Output:
```text
Saved scoring/rain_model.joblib (2.0 MB); reloads with identical predictions on all 25,974 test rows: True
```

**Export.** The fitted champion pipeline, preparation plus model, is saved to `scoring/rain_model.joblib` (2 MB). It reloads with identical predictions on all 25,974 test rows.

- **Which fit is deployed.** The fit on 2008–2015 (training + validation). The 2016–17 test period was kept out on purpose, so that it tests *exactly* the deployed model. A further refit including 2016–17 would use more recent data, but it would be untested. That is the natural first step of a retraining cycle, and it should be checked against new data, for example the rattle package's later years.
- **What `model_meta.json` records:** the cutoff and the rule that chose it, the target definition, the test AUC and calibration, a SHA-256 fingerprint of `semma_prep.py` (the preparation code the model depends on), and the Python, scikit-learn, numpy, pandas and joblib versions. A future scorer can check it runs with the same preparation code and library versions.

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

INPUT.csv holds one row per station and day in the raw weatherAUS format (Date, Location, MinTemp, ...,
RainToday); a RainTomorrow column, if present, is ignored. Include the previous day for each station if you
can: an Evaporation reading that doesn't follow a recorded day is treated as unknown (a possible multi-day
total, notebook 3). Missing values are allowed (they are filled as in training). A station the model has
never seen gets the all-station values for imputation and the "unknown station" code. OUTPUT.csv gets Date, Location, the probability
of more than 1 mm of rain tomorrow, and a yes/no warning at the cutoff chosen in the notebook (5.1).
"""
import json
import sys
from pathlib import Path

import joblib
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))  # semma_prep.py lives next to the notebook
import semma_prep as sp  # noqa: E402


def score(raw):
    model = joblib.load(HERE / "rain_model.joblib")
    meta = json.loads((HERE / "model_meta.json").read_text())
    d = sp.add_features(sp.mark_accumulations(raw.assign(Date=pd.to_datetime(raw["Date"]))))
    p = model.predict_proba(d[sp.NUMERIC + ["Location", "month"]])[:, 1]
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
ref = ref.assign(p=champion.predict_proba(ref[INPUTS])[:, 1])
merged = scored.merge(ref[["Date", "Location", "p", "RainToday", "RainTomorrow"]], on=["Date", "Location"])
print("Script matches the notebook (matched on date and station):", np.allclose(merged["rain_probability"], merged["p"], atol=1e-9))
merged.assign(persistence_warning=(merged["RainToday"] == "Yes").astype(int)).drop(columns="p").sort_values(["Date", "Location"])
```

Output:
```text
Scored 12 station-days; 4 rain warnings -> scoring/example_output.csv

Script matches the notebook (matched on date and station): True
```

Output:
```text
         Date   Location  rain_probability  rain_warning RainToday RainTomorrow  persistence_warning
1  2017-06-23     Darwin          0.002638             0        No           No                    0
0  2017-06-23  Melbourne          0.564822             1        No          Yes                    0
3  2017-06-23      Perth          0.297303             1        No           No                    0
2  2017-06-23     Sydney          0.212477             1        No           No                    0
5  2017-06-24     Darwin          0.003973             0        No           No                    0
6  2017-06-24  Melbourne          0.142662             0       Yes           No                    1
4  2017-06-24      Perth          0.017339             0        No           No                    0
7  2017-06-24     Sydney          0.019122             0        No           No                    0
11 2017-06-25     Darwin          0.008117             0        No          NaN                    0
10 2017-06-25  Melbourne          0.384879             1        No          Yes                    0
9  2017-06-25      Perth          0.010917             0        No           No                    0
8  2017-06-25     Sydney          0.020553             0        No           No                    0
```

**Scoring new days.** `scoring/score_rain.py` (printed above) reads a CSV of station observations in the Bureau's raw format and writes the rain probability and the yes/no warning for each row:

```
python semma/scoring/score_rain.py today.csv predictions.csv
```

**Input rules:**

- The columns are the raw weatherAUS ones.
- Missing values are allowed; they are filled as in training.
- Include the previous day where possible, so that a multi-day evaporation total can be spotted.
- A station the model hasn't seen still gets a score: the all-station medians and the "unknown station" code.

**The example** scores the last three days in the data for Sydney, Melbourne, Perth and Darwin. The script matches the notebook, checked on date and station.

- **Melbourne:** 56% and 38% on the two days that were followed by rain, both warned.
- **Darwin in its dry season:** under 1%.
- **Two false alarms at the low 0.16 cutoff:** Perth on 23 June (30%) and Sydney on 23 June (21%). Both would be silent at the "same volume as persistence" cutoff (0.37).
- **Melbourne on 24 June:** persistence would have warned, since it rained that day. The model gave 14%, and the next day was dry.
- **Darwin's last row (25 June)** has no recorded outcome. That is the real use case: scoring a day whose tomorrow is still unknown.

**Use and upkeep.**

- Issue warnings at the cutoff that suits the user (0.16: catch most rain; 0.37: the same volume as persistence, more accurate; 0.5: few false alarms).
- Each season, re-check AUC, KS and calibration on newly arrived days.
- Refit once a year, or sooner if the AUC drops by more than 0.02.
