# Critique: SEMMA · Whole notebook, round 1

Critic: `claude-opus-5-5` · 2026-11-26 09:27 UTC · cost $0.68 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **7**/10 | **8**/10 | **7**/10 | **7**/10 | **0** |

> A strong, unusually careful notebook. Every SEMMA phase is complete, leakage is checked, uncertainty ranges resample whole weeks, the test period is used once, and both draft changes (the switch to the morning model and the change of cutoff rule) are disclosed. The main weakness is that the deployed morning model was added late. Explore, Modify and the comparison of model types were all built around the full model, so only boosting was tried on the morning inputs, and the morning model gets no features of its own, such as yesterday's afternoon readings. The headline result at the default cutoff rests on a cutoff rule chosen after looking at the test period, and the executive summary doesn't say so.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| NB1 | Done | Sample, Explore, Modify, Model and Assess are all fully developed, with each step's expected output, plus Scoring and Deployment with a script that has been tested. There are no stubs. |
| NB2 | Weak | Handoffs are explicit (2.4 leads to the masking in 3.x, 2.3 to the derived features in 3.5), and the draft changes are disclosed in 4.6, 5.1 and 6.1. But the pivot to the morning model was not carried back into Explore or Modify: the screening and derived features in 2.5 and 3.5 are almost all afternoon-based, and no type of model other than boosting was tried on the morning inputs. |
| NB3 | Done | 'Result in brief' gives the AUC against persistence, the catch rates, calibration and the full-model reference in plain words. It leaves out that the default cutoff rule was chosen after seeing test results. |
| NB4 | Done | Numbers match across sections (0.834/0.641, 63.6/44.3, 23.4/22.9, 21 flagged stations of which 5 persist). There are small slips: 5.4 gives year-to-year changes of '0.009 and 0.002' while 6.1 prints [0.009, 0.001], and the script's docstring shows '--cutoff 0.33' while the default is 0.32. |
| NB5 | Done | 5.4 and 5.5 give conclusions tied to the persistence goal and a long, honest list of limitations (timing of the inputs, one validation year, the test peek behind the cutoff rule, station biases, multi-day targets). |

## Score justifications

- **Methodology coverage (9):** Every phase and output is present and developed. Loop-backs are recorded, though the morning pivot was not carried back into Explore or Modify.
- **Technical soundness (7):** Methods are largely correct and free of leakage, and the numbers are consistent. But the deployed model's type was never compared with the alternatives on the morning inputs, and the default cutoff rule was chosen with knowledge of the test period, which biases the headline cutoff figures.
- **Evidence & reasoning (8):** Claims are backed by outputs, including checks within stations and block-resampled ranges. A few figures are asserted without support (for example 'about 1% of days' for multi-day targets).
- **Goal alignment & insight (7):** Clearly framed around beating persistence at 9 am, with a useful deployment discussion. But most of the feature work serves the reference model, and the most goal-relevant idea is missing: yesterday's afternoon readings and 9 am-to-9 am changes, which are known by 9 am.
- **Clarity & accessibility (7):** Plain definitions and a takeaway after each output. But it is very long and repeats itself (the target definition is restated many times), and 4.6 and 5.3 are dense for a Medium reader.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | soundness | major | 4.6: "The DEPLOYED (morning) model: boosting with only what is known by 9 am ... Its own grid (up to 63 leaves)" | Logistic regression, the tree and the network were compared only on the full inputs. The deployed model's type was chosen by carrying over the full-model result, so the model actually deployed never went through a Model Comparison against other types. | Fit the chosen logistic, tree and network settings, at least, on sp.MORNING. Add them to the 5.1 comparison and the bootstrap gap table, then confirm or revise the choice of boosting. |
| R1-2 | alignment | major | 3.5: "They are only in the full model (reference). The deployed (morning) model (1.1) tests how much can be done without them." | Yesterday's 3 pm humidity, cloud and pressure, the 9 am-to-9 am pressure change, and yesterday's gust are all known by 9 am today. The scoring script already requires yesterday's row. These are the most promising inputs for the stated goal, and they were never derived. | Add lagged features from the previous day (afternoon readings and changes from yesterday's 9 am to today's 9 am) to the morning inputs, screen them as in 2.5, and report the gain against the current morning model. |
| R1-3 | soundness | major | 5.1: "It was switched to the volume-matched cutoff after a first look at the test period showed the KS cutoff drifting." | The headline cutoff figures (64% caught against 44%, fewer false alarms) use a rule chosen with test knowledge. The disclosure is honest, but the summary still leads with these numbers. | In the summary and 5.4, present the originally planned KS-cutoff results next to the default, or treat the default-cutoff figures as indicative only. Ideally, confirm on newer Bureau of Meteorology data (2017 onwards). |
| R1-4 | evidence | minor | Result in brief: "It beats persistence on every count." | This overstates the result. It issues more warnings (26.6% against 22.6%), and the cutoff caveat is missing from the summary. | Reword to 'catches more rain with a lower false-alarm rate', and add a single clause noting that the cutoff rule was chosen after a look at the test period. |
| R1-5 | evidence | minor | 5.5: "The target can still be a two-day total when the day before it is missing, which affects about 1% of days." | The 1% figure is not computed anywhere in the notebook. | Compute the share of target days whose own previous day is missing, and print it in 1.2 or 2.4. |
| R1-6 | clarity | minor | 5.4: "the changes between years (0.009 and 0.002)" against 6.1 output "[0.009, 0.001]"; script docstring "[--cutoff 0.33]" | Small numeric inconsistencies across sections. | Use the unrounded differences consistently and change the docstring example to 0.32. |
| R1-7 | clarity | minor | 6.2: "That threshold is twice the largest year-to-year change seen so far (0.009 ...), rounded up to 0.02." | The code applies a floor, max(0.02, 2x), not rounding. Twice 0.009 is 0.018, so the floor sets the value. | Say: 'twice the largest change (0.018), with a floor of 0.02'. |
| R1-8 | clarity | major | Whole notebook: for example the target definition repeated in the header, 'Result in brief', 1.1, 4.1, 6.1 and the script; and the long bullet blocks in 4.6 and 5.3 | For Medium readers the notebook is very long and repeats itself. The key line of reasoning (morning model against persistence) gets lost among the full-model detail. | State the target once, move the full-model tuning tables to an appendix, and cut 4.6 and 5.3 to their takeaways. |
| R1-9 | alignment | minor | 6.2: "scored from today's row alone, every station's probability changes, rising by 0.04–0.08" | This is a systematic upward bias when yesterday's row is missing in production. It is shown but not treated as a deployment risk. | Add it to 5.5, and either refuse to issue a warning for rows with previous_day_in_file = 0 or flag them as lower confidence. |

## Top revisions

1. Compare logistic regression, the tree and the network against boosting on the morning-only inputs, so that the deployed model goes through its own Model Comparison.
2. Add features from the previous day that are known by 9 am (yesterday's afternoon readings, the 9 am-to-9 am pressure change) and test their gain for the deployed model.
3. Report the planned KS-cutoff test results next to the default cutoff, and state in the executive summary that the cutoff rule was chosen with test knowledge.
4. Shorten the notebook for Medium readers: state the target once and move the full-model tuning detail to an appendix.
5. Fix the small inconsistencies (0.002 vs 0.001, the --cutoff 0.33 example, the wording of the refit threshold) and support the 'about 1% of days' claim with a computed figure.
