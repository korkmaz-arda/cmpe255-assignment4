## 6. Deployment

This phase puts the approved model in front of its users under the conditions set in 5.3: a supervised pilot in which a revenue manager sees the scores and the suggested overbooking level, and makes the decision.

### 6.1 Plan deployment

**Expected output:** deployment plan.

| Step | What | Output |
|---|---|---|
| 1. Export | The final pipeline (preparation + model) and its settings are saved (next cell) | `app/model.joblib`, `app/model_meta.json` |
| 2. Same preparation | `app/features.py` holds a copy of the Phase 3 code. The next cell checks that it gives identical inputs and the same overbooking levels. | The check passes |
| 3. Scoring app | A Streamlit app with two pages: **Score a booking** and **Plan a night** | `app/app.py` |
| 4. Pilot (3 months) | In a real hotel: each morning, export the bookings on the books from the booking system, score them in a batch, and show the suggested levels to the revenue manager, who records their own decision next to it | A pilot log of suggested vs actual decisions and their outcomes |
| 5. Go / no-go | After the pilot: the calibration fix is validated on new data, and walks and empty rooms are compared with the pre-pilot period | Decision on wider use |

Connecting to a real booking system is outside this project. The app works on the dataset's own bookings.

```python
import json, joblib, sklearn

APP_DIR = Path("app")
if APP_DIR.exists():
    joblib.dump(final_model, APP_DIR / "model.joblib", compress=3)
    meta = {
        "features": {"numeric": NUMERIC, "categorical": CATEGORICAL},
        "chosen_model": BEST,
        "trained_on": f"bookings made and finished before {CUTOFF_TEST.date()} ({len(fit_all):,} bookings)",
        "flat_rate": hotel_rate.round(4).to_dict(),
        "variance_factor": chosen_factor,
        "scikit_learn": sklearn.__version__,
        "test_auc": round(results.loc["boosting (chosen)", "AUC"], 4),
    }
    (APP_DIR / "model_meta.json").write_text(json.dumps(meta, indent=2))
    print("Saved", APP_DIR / "model.joblib", f"({(APP_DIR / 'model.joblib').stat().st_size / 1e6:.1f} MB)")

    # The app prepares bookings with its own copy of the Phase 3 code. Check it gives identical inputs.
    import importlib, sys
    sys.path.insert(0, str(APP_DIR.resolve()))
    features = importlib.import_module("features")
    app_data = features.prepare(pd.read_csv(source))
    same = app_data[FEATURES].reset_index(drop=True).equals(data[FEATURES].reset_index(drop=True))
    print("App preparation matches the notebook:", same)
    d0 = nightly_test["model"][0]["dist"]
    same_rule = all(features.overbooking_level(features.widen(d0, 4), 1 / (r + 1)) == overbooking_level(widen(d0, 4), 1 / (r + 1))
                    for r in RATIOS)
    print("App overbooking rule matches the notebook:", same_rule)
    assert same and same_rule
else:
    print("app/ folder not found (e.g. running in Colab without the repository); skipping export.")
```

Output:
```text
Saved app/model.joblib (0.2 MB)
```

Output:
```text
App preparation matches the notebook: True
App overbooking rule matches the notebook: True
```

**The app.** Run it from the repository root:

```
pip install -r crisp-dm/app/requirements.txt
streamlit run crisp-dm/app/app.py
```

- **Score a booking:** enter the booking's details. The app shows the cancellation risk next to the hotel's average, with a reminder that the score is an association, not a cause.
- **Plan a night:** pick a hotel and a night in 2017, and set the cost ratio in the sidebar. The app scores every booking on the books for that night and suggests an overbooking level, using the same rule as 5.1: blocks cancel together, and the range is widened ×4. It compares the model with the flat rate and with what actually happened.

The model file is tied to scikit-learn 1.4.2, which is pinned in the app's requirements. Re-running this notebook rebuilds it.

`[Screenshot of the app: to be added]`

### 6.2 Plan monitoring and maintenance

**Expected output:** monitoring and maintenance plan.

Outcomes arrive late: whether a booking cancels is known only at its arrival date, so every check runs on bookings that have already arrived. The report runs monthly.

| What | Measure | Alarm | Action |
|---|---|---|---|
| Calibration | Predicted vs actual cancellation rate, per hotel | Gap above 5 points for 2 months in a row | Re-fit the per-hotel adjustment (5.3) |
| Ranking | AUC on arrived bookings | Below 0.71 (the test AUC of the lead-time baseline + 0.05) | Retrain; investigate what changed |
| Input drift | Mix of lead-time bands, agents and segments against the training data | Any share moving by more than 10 points | Check the data feed; retrain if it's real |
| Nightly ranges | Share of nights inside the 10–90% range | Below 70% in a month | Re-estimate the widening factor |
| Business | Walked guests and empty rooms against the pre-pilot period | Walks increase | Pause the suggestions; review |

**Retraining:** every 6 months, or when an alarm fires. Retraining re-runs this notebook with new cutoffs, under the same rules: booking-date split, the column audit for any new column, and a fresh test period. The pilot log (6.1) supplies real costs, replacing the assumptions in A3.

```python
# A dry run of the monthly monitoring report on the test period.
monthly = test.assign(p=test_scores["boosting (chosen)"], month=test["booking_date"].dt.to_period("M"))
report = monthly.groupby("month").apply(lambda s: pd.Series({
    "bookings": len(s), "actual cancel %": 100 * s[TARGET].mean(), "predicted %": 100 * s["p"].mean(),
    "AUC": roc_auc_score(s[TARGET], s["p"]) if s[TARGET].nunique() == 2 else np.nan,
    "share with lead > 90 days": 100 * (s["lead_time"] > 90).mean()}))
report.round({"bookings": 0, "actual cancel %": 1, "predicted %": 1, "AUC": 3, "share with lead > 90 days": 1})
```

Output:
```text
         bookings  actual cancel %  predicted %    AUC  share with lead > 90 days
month                                                                            
2017-01    7858.0             34.1         32.6  0.834                       44.2
2017-02    5763.0             35.2         31.8  0.790                       36.2
2017-03    3590.0             29.8         26.6  0.768                       32.4
2017-04    2726.0             31.1         28.0  0.772                       21.8
2017-05    2878.0             29.0         25.9  0.731                        8.7
2017-06    1620.0             28.3         23.8  0.753                        0.0
2017-07    1339.0             27.0         22.6  0.756                        0.0
2017-08     728.0             15.7         15.4  0.714                        0.0
```

**Dry run on the test period.** The predicted rate is below the actual one every month, by between 0.3 and 4.5 points. This is the under-prediction found in 5.1, so the calibration alarm would fire in the first months, as it should. AUC stays between 0.71 and 0.83. The share of long-lead bookings falls to zero by June. That is the data's cut-off, not a change in behaviour: later long-lead bookings arrive after August 2017. It is a reminder that monitoring must wait for outcomes.

### 6.3 Produce final report

**Expected output:** final report and final presentation.

**Final report**

*The problem.* Two Portuguese hotels lose money on cancellations: 37% of bookings cancel. The hotel needs to know, when a booking is made, how likely it is to cancel, in order to set overbooking levels and target retention actions (1.1).

*The approach.* CRISP-DM, with a strict rule: only information known at booking time may be used. The data audit (2.4) found seven columns that are, or may be, recorded later. The model was trained on bookings from before 2017 and tested on bookings made in 2017.

*The results* (5.1):

- The model ranks bookings far better than the baselines: AUC 0.79, against 0.66 for lead time alone.
- Overbooking guided by it would have cost 23–26% less than a flat cancellation rate, in a stylised cost model.
- Its probabilities run a few points low, mainly at the resort. This was the one criterion it failed.

*Decision* (5.3): a supervised pilot, a scoring app (6.1) and a monitoring plan (6.2).

*Limitations:*

- The costs are assumed, not measured.
- Group bookings make nightly counts more uncertain than the model assumes.
- The data covers two hotels from 2015 to 2017.

**Final presentation:** the Medium article and YouTube walkthrough linked in the project README.

### 6.4 Review project

**Expected output:** experience documentation.

**Experience documentation**

- **What worked:**
  - Fixing the success criteria before modelling (1.3). It made the calibration miss visible instead of letting it be explained away.
  - A per-night cost model. It tied the model to the hotel's real decision.
  - Simple outcome comparisons as a leakage audit.
- **What was harder than expected:**
  - The time split. The data's cut-off ends create lead-time skew, and stays cross cutoffs.
  - Group bookings, which break independence.
- **What we would do differently:**
  - Plan rolling validation in Phase 1.
  - Lock the test set away from the start.
  - Ask the hotel for room capacity and real costs. These are the two biggest gaps.
- **The independent critique:** each phase was reviewed by an isolated LLM critic over 2–3 rounds, with every fix checked by a separate verifier (`critiques/`). In Phase 1 the critique reshaped the plan: the booking-date split, the per-night cost model and the pre-registered criteria all came out of it.
