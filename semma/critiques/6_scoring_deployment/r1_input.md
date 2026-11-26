## 6. Scoring and Deployment

*SAS EM nodes: Score, Score Code Export*

SEMMA ends with Assess. SAS Enterprise Miner then exports the scoring code, and this step does the same. The fitted champion is saved, and a small script scores new days.

### 6.1 Export scoring pipeline

**Expected output:** the saved preprocessing + model pipeline.

```python
import json, joblib, sklearn
OUT = Path("scoring")
OUT.mkdir(exist_ok=True)
joblib.dump(champion, OUT / "rain_model.joblib", compress=3)
meta = {"model": CHAMPION, "trained_on": "all station-days 2007-11 to 2015-12 with a known RainTomorrow",
        "cutoff": round(CUTOFF, 4), "cutoff_rule": "maximises KS on the 2015 validation year",
        "inputs": "raw weatherAUS columns for one day; see semma_prep.add_features", "scikit_learn": sklearn.__version__,
        "test_auc": round(roc_auc_score(y_test, p_test), 4)}
(OUT / "model_meta.json").write_text(json.dumps(meta, indent=2))
reloaded = joblib.load(OUT / "rain_model.joblib")
same = np.allclose(reloaded.predict_proba(test[INPUTS].iloc[:2000])[:, 1], p_test[:2000])
print(f"Saved {OUT / 'rain_model.joblib'} ({(OUT / 'rain_model.joblib').stat().st_size / 1e6:.1f} MB); reloads with identical predictions: {same}")
assert same
```

Output:
```text
Saved scoring/rain_model.joblib (1.0 MB); reloads with identical predictions: True
```

**Export.** The fitted champion pipeline, preparation plus model, is saved to `scoring/rain_model.joblib` (1 MB). Its settings go in `model_meta.json`: the cutoff 0.16, the rule that chose it, the scikit-learn version and the test AUC. The pipeline reloads with identical predictions. This is the equivalent of SAS's Score Code Export node. The difference is that SAS emits the scoring code, while here the scoring code is `semma_prep.py` plus the saved pipeline.

### 6.2 Score new observations

**Expected output:** a scoring script and example output.

```python
# Example: the last 3 days in the data for four stations, in the raw format the Bureau publishes (no target).
import subprocess, sys
example = df[df["Location"].isin(["Sydney", "Melbourne", "Perth", "Darwin"])].sort_values("Date").groupby("Location").tail(3)
example.drop(columns=["RainTomorrow"]).to_csv(OUT / "example_input.csv", index=False)
script = OUT / "score_rain.py"
if not script.exists():
    urllib.request.urlretrieve(f"{REPO_RAW}/semma/scoring/score_rain.py", script)
run = subprocess.run([sys.executable, str(script), str(OUT / "example_input.csv"), str(OUT / "example_output.csv")],
                     capture_output=True, text=True)
print(run.stdout or run.stderr)
scored = pd.read_csv(OUT / "example_output.csv", parse_dates=["Date"])
check_p = champion.predict_proba(sp.add_features(example)[INPUTS])[:, 1]
print("Script matches the notebook:", np.allclose(scored["rain_probability"], check_p, atol=1e-9))
scored.merge(example[["Date", "Location", "RainTomorrow"]], on=["Date", "Location"])
```

Output:
```text
Scored 12 station-days; 4 rain warnings -> scoring/example_output.csv
```

Output:
```text
Script matches the notebook: True
```

Output:
```text
         Date   Location  rain_probability  rain_warning RainTomorrow
0  2017-06-23  Melbourne          0.438795             1          Yes
1  2017-06-23     Darwin          0.008354             0           No
2  2017-06-23     Sydney          0.226881             1           No
3  2017-06-23      Perth          0.363311             1           No
4  2017-06-24      Perth          0.028556             0           No
5  2017-06-24     Darwin          0.005795             0           No
6  2017-06-24  Melbourne          0.140343             0           No
7  2017-06-24     Sydney          0.017507             0           No
8  2017-06-25     Sydney          0.027372             0           No
9  2017-06-25      Perth          0.017890             0           No
10 2017-06-25  Melbourne          0.371245             1          Yes
11 2017-06-25     Darwin          0.014879             0          NaN
```

**Scoring new days.** `scoring/score_rain.py` reads a CSV of one or more days of station observations in the Bureau's raw format and writes the rain probability and the yes/no warning for each:

```
python semma/scoring/score_rain.py today.csv predictions.csv
```

The example scores the last three days in the data for Sydney, Melbourne, Perth and Darwin.

- **It matches the notebook exactly.**
- **Darwin in its dry season** gets probabilities under 2%, and the script gives no warnings there.
- **Melbourne** gets 44% and 37% on two days on which it did rain the next day.
- **Two false alarms** come from the low 0.16 cutoff: Sydney on 23 June (23%) and Perth (36%).
- **The last day has no known outcome,** which is exactly the situation the script is for.
