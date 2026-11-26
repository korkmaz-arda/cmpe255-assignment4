## 6. Deployment

This phase puts the approved model in front of its users under the conditions set in 5.3: a supervised pilot in which a revenue manager sees the scores and the suggested overbooking levels, and makes every decision.

### 6.1 Plan deployment

**Expected output:** deployment plan.

| Step | What | Owner | Output |
|---|---|---|---|
| 1. Export | The final pipeline (preparation, model and Platt scaling) and its settings are saved (next cell) | Data scientist | `app/model.joblib`, `app/model_meta.json` |
| 2. Same preparation | `app/features.py` holds a copy of the Phase 3 code. The next cell checks that it gives identical inputs and the same overbooking levels, using the saved widening factor. | Data scientist | The check passes |
| 3. Scoring app | A Streamlit app with two pages: **Score a booking** and **Plan a night** | Data scientist | `app/app.py` |
| 4. Daily batch | In a real hotel: after each booking day, export the bookings on the books from the booking system and score them. Block size is known by then (3.3). | Hotel IT | Daily scores and suggested levels |
| 5. Pilot (6 months) | The revenue manager records their own decision next to the suggestions, and sends the reminders for the A/B test (5.3) | Revenue manager | Pilot log |
| 6. Go / no-go | Apply the rules in 5.3 | Revenue manager and data scientist | Decision |
| Rollback | At any time, the revenue manager can switch the suggestions back to the flat-rate rule, which needs no model | Revenue manager | — |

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
        "variance_factor": {"model": chosen_factor["boosting (chosen)"], "flat rate": chosen_factor["flat rate"]},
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
    saved_factor = json.loads((APP_DIR / "model_meta.json").read_text())["variance_factor"]["model"]
    sample_nights = nightly_test["boosting (chosen)"][::25]
    same_rule = all(features.overbooking_level(features.widen(r["dist"], saved_factor), 1 / (q + 1))
                    == overbooking_level(widen(r["dist"], chosen_factor["boosting (chosen)"]), 1 / (q + 1))
                    for r in sample_nights for q in RATIOS)
    print(f"Overbooking rule compared on {len(sample_nights)} nights x {len(RATIOS)} ratios, factor {saved_factor}")
    print("App overbooking rule matches the notebook:", same_rule)
    assert same and same_rule
else:
    print("app/ folder not found (e.g. running in Colab without the repository); skipping export.")
```

Output:
```text
Saved app/model.joblib (1.1 MB)
```

Output:
```text
App preparation matches the notebook: True
Overbooking rule compared on 20 nights x 4 ratios, factor 3
App overbooking rule matches the notebook: True
```

**The app.** Run it from the repository root:

```
pip install -r crisp-dm/app/requirements.txt
streamlit run crisp-dm/app/app.py
```

- **Score a booking:** enter the booking's details, including how many rooms were booked together in the block. The app shows the cancellation risk next to the hotel's average, with a reminder that the score is an association, not a cause.
- **Plan a night:** pick a hotel and a night in 2017, and set the cost ratio in the sidebar. The app scores every booking on the books for that night and suggests an overbooking level, using the same rule as 5.1 (blocks cancel together, ranges widened by the saved factor). It compares the model with the flat rate and with what actually happened.

The model file is tied to scikit-learn 1.4.2, which is pinned in the app's requirements. Re-running this notebook rebuilds it.

`[Screenshot of the app: to be added]`

### 6.2 Plan monitoring and maintenance

**Expected output:** monitoring and maintenance plan.

Outcomes arrive late: whether a booking cancels is known only at its arrival date. So the outcome checks group bookings by **arrival month**, once the month is over. The data scientist runs the report monthly, and the revenue manager acts on business alarms.

| What | Measure | Alarm | Why this threshold | Action |
|---|---|---|---|---|
| Calibration | Predicted vs actual cancellation rate, per hotel and arrival month | Gap above 5 points for 2 months in a row | 5 points is the tolerance in 1.3. Two months avoids reacting to one noisy month (a hotel-month of 1,300–4,500 bookings varies by about ±2.5 points by chance). | Refit the per-hotel adjustment (5.3) |
| Ranking | AUC per hotel and arrival month | Below 0.71 | The lead-time baseline's test AUC (0.657) + 0.05, the margin required in 1.3 | Retrain; investigate what changed |
| Input mix | Shares of lead-time bands, top agents and segments among bookings *made* each month | A share moving by more than twice its usual month-to-month change in the training data | A booking month is complete at month end in live use. The dataset's cut-off end, which distorts this check in the dry run, doesn't apply then. | Check the data feed; retrain if it's real |
| Nightly ranges | Share of nights inside the 10–90% range | Below 70% in a month | The floor set in 1.2 | Re-estimate the widening factor |
| Business | Realised walks and empty rooms, against the flat-rate level and the same season a year earlier | Walks above the flat rate's level in 2 consecutive months | The revert rule in 5.3 | Revert to the flat rate (6.1 rollback) |

**Retraining:** every 6 months, or when an alarm fires. That gives a full season of new outcomes each time. Retraining re-runs this notebook with new cutoffs, under the same rules: booking-date split, the column audit for any new column, block-aware folds, and a fresh test period. The pilot log (6.1) supplies real costs, replacing the assumptions in A3.

```python
# Dry run of the monthly report. Outcomes are known once guests arrive, so bookings are grouped by
# ARRIVAL month and hotel. It uses every booking that arrived in the test period (made in 2017 or
# earlier), all scored by the final model. Day-use bookings arriving on 1 Jan 2017 finished "by" the
# cutoff and were used for fitting, so they are left out.
arrived = data[(data["arrival"] >= CUTOFF_TEST) & (data["arrival"] < DATA_END)]
print(f"Left out (used for fitting): {arrived.index.isin(fit_all.index).sum()} day-use bookings")
arrived = arrived[~arrived.index.isin(fit_all.index)]
arrived = arrived.assign(p=final_model.predict_proba(arrived[FEATURES])[:, 1], month=arrived["arrival"].dt.to_period("M"))

def month_report(s):
    return pd.Series({"bookings": len(s), "actual %": 100 * s[TARGET].mean(), "predicted %": 100 * s["p"].mean(),
                      "gap (points)": 100 * (s["p"].mean() - s[TARGET].mean()),
                      "AUC": roc_auc_score(s[TARGET], s["p"]),
                      "lead > 90 days %": 100 * (s["lead_time"] > 90).mean()})

report = arrived.groupby(["hotel", "month"]).apply(month_report)
report["calibration alarm"] = (report["gap (points)"].abs() > 5).groupby(level="hotel").transform(
    lambda s: s & s.shift(1, fill_value=False))
report.round({"bookings": 0, "actual %": 1, "predicted %": 1, "gap (points)": 1, "AUC": 3, "lead > 90 days %": 1})
```

Output:
```text
Left out (used for fitting): 1 day-use bookings
```

Output:
```text
                      bookings  actual %  predicted %  gap (points)    AUC  lead > 90 days %  calibration alarm
hotel        month                                                                                             
City Hotel   2017-01    2366.0      44.1         41.6          -2.5  0.879              16.3              False
             2017-02    2585.0      37.5         36.1          -1.4  0.794              19.6              False
             2017-03    3393.0      37.6         38.6           1.0  0.850              30.4              False
             2017-04    3911.0      49.1         46.3          -2.8  0.833              51.5              False
             2017-05    4548.0      48.7         45.7          -3.0  0.824              57.0              False
             2017-06    3964.0      45.6         45.3          -0.3  0.822              61.5              False
             2017-07    3556.0      37.2         36.9          -0.4  0.754              65.8              False
             2017-08    3123.0      35.9         34.4          -1.5  0.723              66.1              False
Resort Hotel 2017-01    1306.0      15.8         18.3           2.6  0.795               9.6              False
             2017-02    1583.0      24.5         20.2          -4.3  0.812              14.8              False
             2017-03    1556.0      25.3         26.4           1.1  0.823              36.5              False
             2017-04    1742.0      30.8         25.7          -5.1  0.813              42.5              False
             2017-05    1757.0      31.0         26.2          -4.8  0.824              54.8              False
             2017-06    1675.0      37.7         28.8          -8.9  0.769              62.1              False
             2017-07    1754.0      37.6         28.6          -9.0  0.752              61.2               True
             2017-08    1800.0      38.5         27.4         -11.1  0.784              54.1               True
```

**Dry run on the test period** (by arrival month, per hotel, all bookings arriving January–August 2017).

- **City hotel:** the gap stays between −3.0 and +1.0 points every month, so no alarm.
- **Resort:** the gap runs from +2.6 in January to −8.9, −9.0 and −11.1 points in June, July and August.
- **The calibration alarm fires in July**, the second month in a row past 5 points, and stays on. Resort summer arrivals are 54–62% long-lead bookings, exactly where 5.1 found the under-prediction. So the monitoring would have caught 5.1's problem within two months, and the per-hotel adjustment from 5.3 is the action it calls for.
- **AUC** stays between 0.72 and 0.88, above the 0.71 alarm.

### 6.3 Produce final report

**Expected output:** final report and final presentation.

**Final report**

*The problem.* Two Portuguese hotels lose money on cancellations: 37% of bookings cancel. The hotel needs to know, by the end of the day a booking is made, how likely it is to cancel, in order to set overbooking levels and target retention actions (1.1).

*The approach.* CRISP-DM, with a strict rule: only information known at booking time may be used. The data audit (2.4) found ten columns that are, or may be, recorded later or unreliable. The model was trained on bookings from before 2017 and tested on bookings made in 2017.

*The results* (5.1):

- The model ranks bookings far better than the baselines: AUC 0.79, against 0.66 for lead time alone.
- Overbooking guided by it would have cost 42–44% less than a flat cancellation rate, in a stylised cost model.
- Its probabilities run a few points low, mainly at the resort and for long-lead bookings. This was the one criterion it failed.
- A simpler logistic regression was cheaper still on the test nights, although not on the validation nights.

*Decision* (5.3): a six-month supervised pilot with logistic regression as a challenger, a scoring app (6.1) and a monitoring plan (6.2). The monitoring would have caught the resort problem within two months.

*Limitations:*

- The costs are assumed, not measured.
- Group bookings make nightly counts more uncertain than the model assumes.
- The data covers two hotels from 2015 to 2017.
- The test set was touched by exploratory runs (5.2).

**Final presentation.** The Medium article and YouTube walkthrough linked in the project README present the project. Their outline:

1. The problem: a third of bookings cancel, and overbooking is a bet.
2. The trap: columns that quietly record the outcome, and how simple comparisons expose them.
3. Time matters: splitting by booking date, and why a random split would flatter the model.
4. The model: what drives risk (agent, lead time, blocks) and what doesn't (a Non Refund label that marks tour-operator blocks).
5. The business test: per-night overbooking, about 40% cheaper than a flat rate.
6. Honest limits: the calibration miss, the challenger, and the pilot.

### 6.4 Review project

**Expected output:** experience documentation.

- **What worked:**
  - Fixing the success criteria before modelling (1.3). It made the calibration miss visible instead of letting it be explained away.
  - A per-night cost model. It tied the model to the hotel's real decision, and it exposed the logistic regression finding.
  - Simple outcome comparisons as a leakage audit.
- **What was harder than expected:**
  - The time split. The data's cut-off ends create lead-time skew, and stays cross cutoffs.
  - Group bookings. They break independence and they leak through any random split.
- **What we would do differently:**
  - Plan rolling validation, and the cost comparison on validation nights, in Phase 1.
  - Lock the test set away from the start.
  - Ask the hotel for room capacity and real costs. These are the two biggest gaps.
- **The independent critique:** each phase was reviewed by an isolated LLM critic over 2–3 rounds, with every fix checked by a separate verifier (`critiques/`). It caught real problems, not just wording:
  - In Phase 1 it reshaped the plan: the booking-date split, the per-night cost model and the pre-registered criteria.
  - In Phase 4 it found the two block leaks.
  - In Phase 6 it found a monitoring plan whose own dry run contradicted it.
