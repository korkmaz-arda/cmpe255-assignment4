## 6. Deployment

This phase puts the approved models in front of their users under the conditions set in 5.3: a supervised pilot in which a revenue manager sees the scores and the suggested overbooking levels, and makes every decision.

### 6.1 Plan deployment

**Expected output:** deployment plan.

| Step | What | Owner | Output |
|---|---|---|---|
| 1. Export | Both fitted pipelines (preparation + model) and their settings are saved (next cell) | Data scientist | `app/model.joblib` (boosting), `app/logistic.joblib`, `app/model_meta.json` |
| 2. Checks | The saved files must reload with identical predictions. `app/features.py` must give identical inputs. The app's overbooking levels (saved model + the shared `cost_model.py`) must equal 5.1's on a sample of nights. | Data scientist | The checks pass (next cell) |
| 3. Scoring app | A Streamlit app with two pages: **Score a booking** and **Plan a night** | Data scientist | `app/app.py` |
| 4. Daily batch | After each booking day, export the bookings on the books, prepare them with `features.prepare` (so block size is computed, never typed), and score them with both models. Bookings that fail `scorable()` (no guests, more than 10 adults) are flagged for manual review. | Hotel IT | Daily scores and the three overbooking levels per night |
| 5. Overbooking (pilot) | The revenue manager records their own level first, then sees the suggestions, and decides | Revenue manager | Pilot log: all four levels and the outcome |
| 6. Reminder list (pilot) | Arrivals in the next 30 days with boosting risk in the top 10%. A random half is contacted. | Revenue manager (front office sends) | A/B log: who was reminded, and whether they cancelled |
| 7. Go / no-go | Apply the rules in 5.3 after six months | Revenue manager and data scientist | Decision |
| Rollback | At any time, switch the suggestions back to the flat-rate rule, which needs no model | Revenue manager | — |

Deposit policy is out of scope (5.3). Connecting to a real booking system is outside this project, so the app works on the dataset's own bookings.

```python
import json, joblib, sklearn

APP_DIR = Path("app")
if APP_DIR.exists():
    joblib.dump(final_model, APP_DIR / "model.joblib", compress=3)
    joblib.dump(logistic_model, APP_DIR / "logistic.joblib", compress=3)   # drives the overbooking suggestions (5.3)
    meta = {
        "features": {"numeric": NUMERIC, "categorical": CATEGORICAL},
        "ranking_model": f"{BEST} ({CAL_CHOICE})",
        "overbooking_model": "logistic regression C=0.1",
        "trained_on": f"bookings made and finished before {CUTOFF_TEST.date()} ({len(fit_all):,} bookings)",
        "flat_rate": hotel_rate.round(4).to_dict(),
        "variance_factor": {"boosting": chosen_factor["boosting (chosen)"], "logistic": chosen_factor["logistic regression"],
                            "flat rate": chosen_factor["flat rate"]},
        "scikit_learn": sklearn.__version__,
        "test_auc": round(results.loc["boosting (chosen)", "AUC"], 4),
    }
    (APP_DIR / "model_meta.json").write_text(json.dumps(meta, indent=2))
    print("Saved", APP_DIR / "model.joblib", f"({(APP_DIR / 'model.joblib').stat().st_size / 1e6:.1f} MB) and logistic.joblib")

    # 1. The saved files give the same probabilities as the models in memory.
    sample_rows = test.sample(2000, random_state=SEED)[FEATURES]
    for file, model in [("model.joblib", final_model), ("logistic.joblib", logistic_model)]:
        same_p = np.allclose(joblib.load(APP_DIR / file).predict_proba(sample_rows), model.predict_proba(sample_rows))
        print(f"{file} reloads with identical predictions:", same_p)
        assert same_p
    # 2. The app prepares bookings with its own copy of the Phase 3 code. Check it gives identical inputs.
    import importlib, sys
    sys.path.insert(0, str(APP_DIR.resolve()))
    features = importlib.import_module("features")
    app_data = features.prepare(pd.read_csv(source))
    same = app_data[FEATURES].reset_index(drop=True).equals(data[FEATURES].reset_index(drop=True))
    print("App preparation matches the notebook:", same)
    assert same
    # 3. The app's overbooking levels (saved models + the shared cost_model.py) equal the 5.1 levels, on 20 nights x 4 ratios.
    saved_lr = joblib.load(APP_DIR / "logistic.joblib")
    p_saved = pd.Series(saved_lr.predict_proba(data[FEATURES])[:, 1], index=data.index)
    nightly_saved = cm.nightly_distributions(test_nights, p_saved, data["batch_id"], blocks=True)[::25]
    levels_app = cm.night_costs(nightly_saved, meta["variance_factor"]["logistic"])["level"].to_numpy()
    levels_nb = costs[costs["method"] == "logistic regression"].set_index(["hotel", "night", "ratio"]).loc[
        [(r["hotel"], r["night"], q) for r in nightly_saved for q in RATIOS], "level"].to_numpy()
    print(f"App overbooking levels match 5.1 on {len(nightly_saved)} nights x {len(RATIOS)} ratios:", np.array_equal(levels_app, levels_nb))
    assert np.array_equal(levels_app, levels_nb)
else:
    print("app/ folder not found (e.g. running in Colab without the repository); skipping export.")
```

Output:
```text
Saved app/model.joblib (0.1 MB) and logistic.joblib
```

Output:
```text
model.joblib reloads with identical predictions: True
logistic.joblib reloads with identical predictions: True
```

Output:
```text
App preparation matches the notebook: True
```

Output:
```text
App overbooking levels match 5.1 on 20 nights x 4 ratios: True
```

**The app.** Run it from the repository root:

```
pip install -r crisp-dm/app/requirements.txt
streamlit run crisp-dm/app/app.py
```

- **Score a booking:** enter the booking's details. The block size is the number of identical bookings made the same day, as in 3.3. The app shows the boosting model's cancellation risk next to the hotel's average, with a reminder that the score is an association, not a cause.
- **Plan a night:** pick a hotel and a night in 2017, and set the cost ratio in the sidebar. The app scores every booking on the books for that night and shows the overbooking level suggested by logistic regression, the boosting level and the flat-rate level. It uses the rule from 5.1 (blocks cancel together, ranges widened by each model's saved factor) and compares each level with what actually happened.

The model files are tied to scikit-learn 1.4.2, which is pinned in the app's requirements. Re-running this notebook rebuilds them. `model.joblib` is 0.1 MB: the final boosting model is 50 small trees, and the reload check confirms identical predictions.

![The app's "Plan a night" page](app/screenshot_plan_a_night.png)

*The "Plan a night" page: each method's suggested overbooking level for one hotel-night, and what it would have cost.*

### 6.2 Plan monitoring and maintenance

**Expected output:** monitoring and maintenance plan.

Outcomes arrive late: whether a booking cancels is known only at its arrival date. So the outcome checks group bookings by **arrival month**, once the month is over, and they **lag**. Two faster signals help: an early indicator, and the nightly ranges, which are checked night by night. Both models are monitored. Logistic regression sets the overbooking levels, and boosting ranks bookings for reminders. The data scientist runs the report monthly, and the revenue manager acts on business alarms.

| What | Measure | Alarm | Why this threshold | Action |
|---|---|---|---|---|
| Calibration | Predicted vs actual rate, per model, hotel and arrival month | Gap beyond ±5 points for 2 months in a row | 5 points is the 1.3 tolerance. A hotel-month varies by chance by about ±1.7 to ±3.7 points (dry run, resampling whole blocks), so 5 points twice is unlikely to be luck. | Refit that model's per-hotel, per-band adjustment (5.3) |
| Early warning | Bookings already cancelled 30+ days before arrival, against what the model expects by then. Complete at the start of each arrival month. | Below −5 points for 2 arrival months in a row | Same threshold as calibration, applied a month earlier. Its level is biased (dry run), so treat it as a prompt to look, not proof. | Check calibration early; consider the adjustment |
| Nightly ranges | Share of nights inside the logistic model's 10–90% range (how far apart the plausible low and high counts of cancellations are, stretched for group bookings) | Below 70% in a month | The floor set in 1.2 | Re-estimate the widening factor; review calibration |
| Ranking | Boosting's AUC margin over the lead-time baseline, per hotel and arrival month (AUC: the chance a random cancelled booking scores above a random kept one) | Margin below 0.05 | The margin required in 1.3, on the same bookings | Retrain; investigate what changed |
| Input mix | Shares of lead-time bands, top agents and segments among bookings *made* each month | A share moving by more than twice its usual month-to-month change in the training data | A booking month is complete at month end in live use. The dataset's cut-off end doesn't apply then. | Check the data feed; retrain if it's real |
| Business | Cost per night of the logistic suggestion against the flat rate, both computed from the night's actual cancellations (the pilot log records the levels) | Above the flat rate in 2 consecutive months (too many walked guests *or* too many empty rooms) | The revert rule in 5.3 | Revert to the flat rate (6.1 rollback) |
| Reminders | Cancellation rate, reminded vs not, top 10% of risk | Reviewed at 6 months | About 1,500 guests per arm detects a 4-point drop (5.1) | Keep reminders if the drop is at least 4 points and significant |

**Retraining:** every 6 months, or when an alarm fires. That gives a full season of new outcomes each time, and the dry run shows ranking fading with time since training. Retraining re-runs this notebook with new cutoffs, under the same rules: booking-date split, the column audit for any new column, block-aware folds, and a fresh test period. The pilot log (6.1) supplies real costs, replacing the cost assumptions of 1.2 (A3).

```python
# Dry run of the monthly report on all 2017 arrivals not used for fitting. This is wider than the 5.1 test set:
# it also includes bookings made in 2016 for 2017 stays. Outcomes are known once guests arrive, so bookings are
# grouped by ARRIVAL month and hotel. Both models are monitored: logistic regression sets the overbooking levels,
# and boosting ranks bookings for reminders.
arrived = data[(data["arrival"] >= CUTOFF_TEST) & (data["arrival"] < DATA_END)]
n_fit = arrived.index.isin(fit_all.index).sum()
print(f"Left out because they were used for fitting: {n_fit} day-use booking{'s' if n_fit != 1 else ''} on 1 Jan 2017")
arrived = arrived[~arrived.index.isin(fit_all.index)]
arrived_2017 = arrived
arrived = arrived.assign(p_boost=final_model.predict_proba(arrived[FEATURES])[:, 1],
                         p_logit=logistic_model.predict_proba(arrived[FEATURES])[:, 1],
                         p_lead=lead_model.predict_proba(arrived[["lead_time"]])[:, 1],
                         month=arrived["arrival"].dt.to_period("M"))

# Early indicator, complete at the start of each arrival month: bookings already cancelled 30+ days before arrival,
# against what the model expects by then (its risk x the share of cancellations made 30+ days ahead among
# fitting bookings of the same hotel and lead-time band).
BANDS_EW = [-1, 30, 90, 180, 800]
ew_band = lambda d: pd.cut(d["lead_time"], BANDS_EW).astype(str)
fc = fit_all[fit_all[TARGET] == 1]
fc_early = (fc["reservation_status"] == "Canceled") & ((fc["arrival"] - pd.to_datetime(fc["reservation_status_date"])).dt.days >= 30)
early_share = fc_early.groupby([fc["hotel"], ew_band(fc)]).mean()
share_row = early_share.reindex(pd.MultiIndex.from_arrays([arrived["hotel"], ew_band(arrived)])).fillna(0).to_numpy()

def gap_noise(s, col, n=500):
    """95% chance range of a hotel-month's calibration gap, resampling whole blocks."""
    g = s.groupby("batch_id").agg(y=(TARGET, "sum"), p=(col, "sum"), size=(TARGET, "size")).to_numpy()
    idx = np.random.default_rng(SEED).integers(0, len(g), size=(n, len(g)))
    return 100 * 1.96 * ((g[idx, 1].sum(axis=1) - g[idx, 0].sum(axis=1)) / g[idx, 2].sum(axis=1)).std()

def month_report(s):
    days_ahead = (s["arrival"] - pd.to_datetime(s["reservation_status_date"])).dt.days
    early_actual = ((s["reservation_status"] == "Canceled") & (days_ahead >= 30)).mean()
    out = {"bookings": len(s), "actual %": 100 * s[TARGET].mean()}
    for tag, col in [("logistic", "p_logit"), ("boosting", "p_boost")]:
        out[f"{tag} gap"] = 100 * (s[col].mean() - s[TARGET].mean())
        out[f"{tag} chance ±"] = gap_noise(s, col)
        out[f"{tag} early gap"] = 100 * ((s[col] * share_row[arrived.index.get_indexer(s.index)]).mean() - early_actual)
    out["boosting AUC"] = roc_auc_score(s[TARGET], s["p_boost"])
    out["boosting AUC margin over lead time"] = out["boosting AUC"] - roc_auc_score(s[TARGET], s["p_lead"])
    return pd.Series(out)

report = arrived.groupby(["hotel", "month"]).apply(month_report)
two_in_a_row = lambda flag: flag.groupby(level="hotel").transform(lambda s: s & s.shift(1, fill_value=False))
for tag in ["logistic", "boosting"]:
    report[f"{tag} calibration alarm"] = two_in_a_row(report[f"{tag} gap"].abs() > 5)
    report[f"{tag} early alarm"] = two_in_a_row(report[f"{tag} early gap"] < -5)
report = report.round({c: (3 if "AUC" in c else 1) for c in report.columns if report[c].dtype != bool})
print("Logistic regression (sets the overbooking levels):")
display(report[["bookings", "actual %"] + [c for c in report.columns if c.startswith("logistic")]])
print("Boosting (ranks bookings for reminders):")
report[[c for c in report.columns if c.startswith("boosting")]]
```

Output:
```text
Left out because they were used for fitting: 1 day-use booking on 1 Jan 2017
```

Output:
```text
Logistic regression (sets the overbooking levels):
```

Output:
```text
                      bookings  actual %  logistic gap  logistic chance ±  logistic early gap  logistic calibration alarm  logistic early alarm
hotel        month                                                                                                                             
City Hotel   2017-01    2366.0      44.1          -1.5                2.1                -8.9                       False                 False
             2017-02    2585.0      37.5          -0.4                3.5                -3.0                       False                 False
             2017-03    3393.0      37.6           2.5                2.0                -2.6                       False                 False
             2017-04    3911.0      49.1          -1.3                1.8                -7.3                       False                 False
             2017-05    4548.0      48.7          -0.7                1.8                -2.9                       False                 False
             2017-06    3964.0      45.6           3.0                2.4                -0.5                       False                 False
             2017-07    3556.0      37.2           7.1                3.2                 5.9                       False                 False
             2017-08    3123.0      35.9           5.4                3.2                 3.4                        True                 False
Resort Hotel 2017-01    1306.0      15.8           2.4                3.0                -0.0                       False                 False
             2017-02    1583.0      24.5          -5.3                2.7                -2.8                       False                 False
             2017-03    1556.0      25.3          -0.2                2.8                -1.2                       False                 False
             2017-04    1742.0      30.8          -5.8                2.8                -5.7                       False                 False
             2017-05    1757.0      31.0          -3.8                2.8                -4.4                       False                 False
             2017-06    1675.0      37.7          -7.5                2.7                -6.4                       False                 False
             2017-07    1754.0      37.6          -7.8                2.2                -7.5                        True                  True
             2017-08    1800.0      38.5          -9.9                2.2                -8.0                        True                  True
```

Output:
```text
Boosting (ranks bookings for reminders):
```

Output:
```text
                      boosting gap  boosting chance ±  boosting early gap  boosting AUC  boosting AUC margin over lead time  boosting calibration alarm  boosting early alarm
hotel        month                                                                                                                                                           
City Hotel   2017-01          -3.8                2.2               -10.1         0.880                               0.126                       False                 False
             2017-02          -2.4                3.7                -4.4         0.809                               0.110                       False                 False
             2017-03           0.3                1.9                -4.2         0.839                               0.226                       False                 False
             2017-04          -3.4                2.2                -9.5         0.819                               0.166                       False                 False
             2017-05          -4.2                1.7                -6.2         0.813                               0.135                       False                  True
             2017-06          -1.3                2.0                -4.6         0.822                               0.170                       False                 False
             2017-07          -1.3                2.3                -1.6         0.740                               0.139                       False                 False
             2017-08          -1.8                2.5                -2.8         0.711                               0.139                       False                 False
Resort Hotel 2017-01           3.8                3.5                 0.9         0.805                               0.043                       False                 False
             2017-02          -2.9                2.6                -2.3         0.800                               0.072                       False                 False
             2017-03           0.7                3.0                -1.5         0.810                               0.095                       False                 False
             2017-04          -4.8                2.8                -6.0         0.804                               0.148                       False                 False
             2017-05          -4.9                2.8                -5.5         0.818                               0.158                       False                  True
             2017-06          -8.7                2.6                -8.4         0.756                               0.132                       False                  True
             2017-07          -8.6                2.2                -8.7         0.744                               0.144                        True                  True
             2017-08         -10.9                2.1                -9.7         0.778                               0.160                        True                  True
```

```python
# Business and nightly-range alarms on the 2017 test nights: the suggested (logistic) level against the flat rate, at 3:1.
c3 = costs[costs["ratio"] == 3].assign(month=lambda t: t["night"].dt.to_period("M"))
monthly_cost = c3.pivot_table(index=["hotel", "month"], columns="method", values="cost", aggfunc="sum")[["logistic regression", "flat rate"]]
cover = {}
for (hotel, night), r in zip([(r["hotel"], r["night"]) for r in nightly_test["logistic regression"]], nightly_test["logistic regression"]):
    cdf = np.cumsum(cm.widen(r["dist"], chosen_factor["logistic regression"]))
    cover[(hotel, night)] = np.searchsorted(cdf, 0.10) <= r["actual"] <= np.searchsorted(cdf, 0.90)
cover = pd.Series(cover)
cover_m = 100 * cover.groupby([cover.index.get_level_values(0).rename("hotel"),
                               pd.PeriodIndex(cover.index.get_level_values(1), freq="M").rename("month")]).mean()
monthly_cost["nights inside 10-90% range %"] = cover_m.reindex(monthly_cost.index)
monthly_cost["business alarm"] = two_in_a_row(monthly_cost["logistic regression"] > monthly_cost["flat rate"])
monthly_cost.round(0)
```

Output:
```text
method                logistic regression  flat rate  nights inside 10-90% range %  business alarm
hotel        month                                                                                
City Hotel   2017-01                  688       1235                         100.0           False
             2017-02                  642        910                          93.0           False
             2017-03                  500       1342                          97.0           False
             2017-04                  758       2334                          97.0           False
             2017-05                  743       2444                          97.0           False
             2017-06                  526       2059                          97.0           False
             2017-07                 1232        938                          65.0           False
             2017-08                  590        641                          97.0           False
Resort Hotel 2017-01                  253        282                         100.0           False
             2017-02                  411        488                          89.0           False
             2017-03                  536       1145                         100.0           False
             2017-04                  641       1017                          77.0           False
             2017-05                  790       1163                          81.0           False
             2017-06                  773       1825                          73.0           False
             2017-07                  958       1833                          68.0           False
             2017-08                 1139       1927                          29.0           False
```

**Dry run on all 2017 arrivals and test nights** (by arrival month, per hotel). This includes bookings made in 2016 for 2017 stays, so it is wider than the 5.1 test set.

**Calibration**, logistic regression (the overbooking model):

- **Resort:** −7.5, −7.8 and −9.9 points in June, July and August. The alarm fires at the end of July.
- **City hotel:** the *opposite* problem appears in summer, at +7.1 and +5.4 points in July and August. The alarm fires at the end of August. Over-prediction pushes overbooking up, which is the walk-risk direction noted in 5.1.

**Calibration**, boosting:

- **Resort:** −8.7, −8.6 and −10.9 points in June to August. The alarm fires at the end of July.
- **City hotel:** consistently 1–4 points low. January, April and May are outside their chance ranges, so the bias is real but within tolerance, and no alarm fires.

**Timing.** The calibration alarm fires only after the summer peak. The early indicator is faster:

- For boosting, its alarm fires at the start of May for the resort, about 2.5 months before the calibration alarm.
- It also fires for the city hotel in May. That is a false alarm in the sense that the city's final gaps stay within 5 points, though they are genuinely low.
- For logistic regression, the resort's early alarm fires at the start of July.

So the early indicator is a useful prompt, but it needs a pilot period to set its own baseline. The chance ranges are ±1.7 to ±3.7 points.

**Nightly ranges and business** (second table), logistic regression on test nights at 3:1:

- The resort's share of nights inside the 10–90% range falls to 68% in July and 29% in August, and the city's to 65% in July. So the nightly-range alarm fires *during* July, earlier than the monthly calibration check.
- The business alarm never fires. The suggested level beats the flat rate in every month except City July (1,232 against 938), and that happens only once.

**Ranking:** boosting's margin over lead time alone stays between 0.04 and 0.23. The resort's January (0.04, a small month with few long-lead bookings) would trip the ranking alarm once. The city's AUC drifts down from 0.88 in January to 0.71 in August as arrivals move further from the training data, which supports retraining every 6 months.

### 6.3 Produce final report

**Expected output:** final report and final presentation.

**Final report**

*The problem.* Two Portuguese hotels lose money on cancellations: 37% of bookings cancel. The hotels need to know, by the end of the day a booking is made, how likely it is to cancel. They use that to set overbooking levels (selling more rooms than they have) and to target reminders (1.1).

*The approach.* CRISP-DM, with a strict rule: only information known at booking time may be used. The data audit (2.4) found ten columns that are, or may be, recorded later or unreliable. The models were trained on bookings from before 2017 and tested on bookings made in 2017.

*The results* (5.1). These figures changed during review as leaks were fixed; see 5.2, "Results moved during review".

- **Ranking.** A boosting model ranks bookings far better than the baselines. Its AUC, the chance that a random cancelled booking scores above a random kept one, is 0.79, against 0.66 for lead time alone.
- **Overbooking.** A simpler logistic regression did better here. In a stylised per-night cost model, it cut the cost of empty rooms and walked guests (guests turned away because the hotel is full) by 45–49% against a flat cancellation rate. The boosting model cut it by 35–40%: on average, its forecast of cancelled rooms per night was about 14 below the actual count.
- **The caveat.** Logistic regression was chosen for overbooking only after the test results were seen, so its figures are optimistic.
- **Calibration.** Both models' probabilities are off for some bookings. The overall gap is about 2 points, but resort bookings made more than 30 days ahead are 8–16 points too low. This was the one criterion both failed.

*Decision* (5.3):

- A six-month supervised pilot. Logistic regression suggests overbooking levels, with boosting as the alternative, and boosting picks the guests to remind in an A/B test. Deposit policy is out of scope (3.3).
- A scoring app (6.1).
- A monitoring plan (6.2). In the dry run, the monthly calibration alarm for the resort would have fired only at the end of July, after the summer peak. The early indicator and the nightly ranges pointed the same way from May and July, so the pilot should act on them.

*Limitations:*

- The costs are assumed, not measured, and they overstate block releases.
- Group bookings make nightly counts more uncertain than the models assume.
- The data covers two hotels from 2015 to 2017.
- The test set was touched by exploratory runs and by the model switch (5.2).

**Final presentation.** The Medium article and YouTube walkthrough linked in the project README present the project. Their outline:

1. The problem: a third of bookings cancel, and overbooking is a bet.
2. The trap: columns that quietly record the outcome, and how simple comparisons expose them.
3. Time and groups matter: splitting by booking date, and keeping block bookings together in every split.
4. The models: what drives risk (lead time, agent, blocks) and what doesn't (a Non Refund label that marks tour-operator blocks).
5. The business test: the most accurate model is not the cheapest. Logistic regression cuts the flat rate's cost by almost half.
6. Honest limits: the calibration miss at the resort, the pilot, and the monitoring that would catch it.

### 6.4 Review project

**Expected output:** experience documentation.

- **What worked:**
  - Fixing the success criteria before modelling (1.3). It made the calibration miss visible instead of letting it be explained away.
  - A per-night cost model. It tied the models to the hotel's real decision, and it showed that the more accurate model was not the cheaper one.
  - Simple outcome comparisons as a leakage audit.
- **What was harder than expected:**
  - The time split. Near the ends of the data, the bookings are mostly short-lead, and some stays span the split date.
  - Group bookings. They break independence, and they leak through any random split.
- **What we would do differently:**
  - Plan rolling validation over the full population, and a cost comparison on validation nights, in Phase 1.
  - Lock the test set away from the start.
  - Ask the hotel for room capacity and real costs. These are the two biggest gaps.
- **The independent critique:** each phase was reviewed by an isolated LLM critic over 2–3 rounds, with every fix checked by a separate verifier (`critiques/`). It caught real problems, not just wording:
  - In Phase 1 it reshaped the plan: the booking-date split, the per-night cost model and the pre-registered criteria.
  - In Phase 4 it found the two block leaks and the short-lead validation set.
  - In Phase 5 it asked for the cost comparison against all methods, which revealed that logistic regression is cheaper.
  - In Phase 6 it found a monitoring plan whose own dry run contradicted it.
