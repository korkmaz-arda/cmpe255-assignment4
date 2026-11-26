# Verification: CRISP-DM · 5. Evaluation, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 04:56 UTC · cost $0.16 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Seven of eight issues are resolved with evidence in the new text. R1-8 is partial: the unit is renamed, the share is given and the newsvendor rule is explained, but the helper code is still inline and the scale is booking-nights, not room-nights available. New problems: the 'halves the cost' overstatement, the untested explanation for the logistic reversal, and an unverifiable claim about test-set discipline.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | "The test bookings are used here for the formal evaluation. 5.2 explains how earlier exploratory runs touched them." |
| R1-2 | yes | resolved | New scorecard row "Nightly ranges (1.2) ... 73% (model), 74% (flat rate) ✅ Pass". Coverage is now above the 70% floor (73%), so it is no longer a failure that needs listing as a condition. |
| R1-3 | yes | resolved | The cost table now has the lead-time and logistic columns, each with its own factor (3/4/8/4). A sensitivity cell shows factors x3, x4 and x6 (35.1–40.1% saving). The bootstrap compares the model against logistic regression. The finding that logistic is cheaper on test nights is reported openly. |
| R1-4 | yes | resolved | The table gives forecast error (15.6 vs 27.5), bias and range width (48.7 vs 78.6) per method. The counterfactual with the flat rate's ranges gives "share of saving from better forecasts %" of 100.4/73.5/61.0/54.3. The text concludes that most of the saving comes from better forecasts. |
| R1-5 | yes | resolved | "These gains are consistent with 2.4's timing evidence... The gain could be partly genuine, for example if some special requests are made at booking, so this is a reasoned exclusion, not a proof." |
| R1-6 | yes | resolved | "Overall the model predicts 29.8% against an actual 31.7%", traced to long-lead bookings. The re-check table now has a bookings column (7 bookings in the 400–800 band) and the text says "only 276 ... Treat that part of the curve as uncertain". There is a separate "A caution on these curves" paragraph on correlated inputs. |
| R1-7 | yes | resolved | 5.3 sets a six-month scope, a daily routine and monthly measures (walked guests, empty rooms, cost at 3:1, calibration gap). It gives rules to go to A, switch to the challenger or revert to the flat rate. The switch rule has no margin ("if its realised cost over the pilot is lower"), which is minor. |
| R1-8 | yes | partially_resolved | The unit is renamed 'empty-room equivalents' and defined, and the newsvendor rule is explained in a sentence. The cost is given as a share of booking-nights (14.9% vs 8.5%), not of total room-nights available. The long helper code (count_distribution, widen, nightly_distributions) is still inline and was not moved or collapsed. |

## New problems introduced by the revision

- 5.3 option D says the model "halves the flat rate's cost". The measured saving is 42–44%, so this overstates it.
- The claim that the chosen model loses to logistic regression on test nights because "the flexible trees extrapolate to them less well" is asserted, not tested. The bootstrap shows logistic cheaper in 99.9% of resamples at 4:1 (the chosen model is cheaper in only 0.1%). Keeping boosting rests only on the validation-night comparison, a weaker basis than the text implies.
- The 5.2 test-set discipline row asserts that later changes (early stopping, block-aware folds, dropping previous cancellations) came from critique, not from test results. The text gives no evidence for this, and the final model was changed (Platt scaling, make_final), which moves all the test numbers.
- The criterion 3 'pass' is judged against the flat rate only, yet the section shows logistic regression is clearly cheaper. This is acknowledged but not reflected in the scorecard.
- Cost shares are given per booking-night, but the cost mixes walked guests weighted by the ratio, so '14.9% of booking-nights' is a loose phrasing.
