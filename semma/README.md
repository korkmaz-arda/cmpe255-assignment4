# Project 2: SEMMA, Rain Tomorrow in Australia

**Methodology:** SEMMA (Sample, Explore, Modify, Model, Assess), developed by SAS Institute for SAS Enterprise Miner
**Dataset:** [Rain in Australia](https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package), the `weatherAUS` data from the rattle R package. Source: Australian Bureau of Meteorology. 145,460 daily observations from 49 weather stations, November 2007 to June 2017. It rained on 21.9% of the following days. See [`data/`](data/).
**Analysis goal:** Predict whether it will rain tomorrow (more than 1 mm) at a station, using that station's observations today. The model has to beat the simple persistence rule "rain tomorrow if it rained today". That rule is already informative: it rains on 45.8% of days after a rainy day, against 15.1% after a dry one. Models are assessed the way SAS assesses them: ROC/AUC, Gini, KS, and lift and captured response by decile.
**Notebook:** [`semma_rain_australia.ipynb`](semma_rain_australia.ipynb) · [Open in Colab](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/semma/semma_rain_australia.ipynb)

The results come from a local run with Python 3.11 and the package versions in [`requirements.txt`](../requirements.txt). On Colab's own servers, newer versions give slightly different numbers.

## Results

The target is more than 1 mm of rain in the 24 hours from 9 am today to 9 am tomorrow. Readings taken at 3 pm, and the day's sunshine, gusts and maximum temperature, fall *inside* that window, so the deployed model uses only what is known by 9 am.

- **Deployed (morning) model:** gradient boosting on the 9 am inputs. On January 2016 – June 2017 its AUC is **0.83**, against 0.64 for persistence ("rain tomorrow if it rained today").
- **At its default cutoff** it catches **64%** of rainy days against persistence's 44%, with slightly fewer false alarms, while issuing somewhat more warnings (27% of days against 23%). That cutoff rule was settled after a first look at the test period, so these figures are slightly optimistic; the planned KS cutoff catches 81% with more false alarms.
- **Calibrated:** 23.4% predicted against 22.9% actual.
- **Full model (reference):** using every input reaches 0.89, but those inputs describe rain already under way, so it is not deployed.

## Phase checklist

The Python steps mirror SAS Enterprise Miner nodes; the numbers are notebook sections.

| Step | Sub-tasks | SAS Enterprise Miner nodes | Where |
|---|---|---|---|
| **Sample** | Target and input roles, with when each input is known; rows without a target; time-ordered partition (train 2007–14, validation 2015, test 2016–17); representativeness | Input Data, Sample, Data Partition | 1.1–1.3 ✅ |
| **Explore** | Distributions; rain rate by input, station and season; correlations and variable clusters; missing data and multi-day totals; single-input screening | StatExplore, Graph Explore, MultiPlot, Variable Clustering, Variable Selection | 2.1–2.5 ✅ |
| **Modify** | Never-recorded variables; station-month imputation with instrument flags; wind-direction encoding; log transforms; derived features (pressure, humidity and temperature changes) | Impute, Replacement, Transform Variables, Interactive Grouping, Drop | 3.1–3.6 ✅ |
| **Model** | Baselines (persistence, climatology); logistic regression, decision tree, neural network and gradient boosting, tuned on 2015 with one selection rule; the morning model | Regression, Decision Tree, Neural Network, Gradient Boosting | 4.1–4.6 ✅ |
| **Assess** | ROC/AUC, Gini, KS, misclassification; lift and captured response; calibration; every station; the test period, used once; limitations | Model Comparison, Cutoff, Score | 5.1–5.5 ✅ |
| *Scoring and Deployment (beyond SEMMA)* | Export the pipeline with fingerprints of the model and preparation code; a scoring script for each morning's observations | Score, Score Code Export | 6.1–6.2 ✅ |

**Scoring:** `python semma/scoring/score_rain.py yesterday_and_today.csv predictions.csv` (see [`scoring/`](scoring/)).

## Data issues and how they were handled

- **Variables missing for entire stations:** some stations never record some variables. Sunshine is never recorded at 19 of the 49 stations, Evaporation at 16, Cloud cover at 12, Pressure at 4 and wind gust direction at 2. Overall missing rates are Sunshine 48%, Evaporation 43%, Cloud3pm 41%, Cloud9am 38% and Pressure 10%. Imputing these with a global mean would invent readings that never existed. *Handled:* station-month medians with per-instrument "filled" flags (3.2); boosting handles gaps natively.
- **Missing target:** 2.2% of rows have no `RainTomorrow` value. *Handled:* dropped; Melbourne loses almost all of 2015 (1.2).
- **Multi-day totals:** a rainfall or evaporation reading after a missing day is often a total for several days (2.4). *Handled:* masked (3).
- **Uneven coverage:** stations join at different times, up to March 2013. 2007 has only 61 rows and 2017 covers only half a year.
- **Correlated neighbouring days:** a random train/test split would put consecutive days of the same station on both sides, which inflates scores. *Handled:* time-ordered split; uncertainty ranges resample whole weeks.
- **Skew:** `Rainfall` is mostly 0, with a maximum of 371 mm.

An optional further check: the current rattle package extends `weatherAUS` to January 2026. Those later observations could serve as a genuine out-of-time test of the final model.

## Critique log

Every phase is reviewed by an isolated LLM critic over several rounds, as described in [`../critic/`](../critic/). Each round's prompt, raw output, changes and verification are in [`critiques/`](critiques/). The table below is generated by `critic/run_critique.py`.

<!-- critique-status:start -->
| Phase | Round 1 | Round 2 | Round 3 | Status | Blind judge prefers |
|---|---|---|---|---|---|
| [1. Sample](critiques/1_sample/) | 9/7/7/8/8 | 9/6/7/8/8 | 9/7/7/8/8 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [2. Explore](critiques/2_explore/) | 8/6/6/7/8 | 9/8/6/8/8 | 9/7/7/9/8 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [3. Modify](critiques/3_modify/) | 7/6/6/7/8 | 8/5/6/8/7 · 1 blocking | 8/7/7/8/7 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [4. Model](critiques/4_model/) | 9/6/6/7/7 | 9/8/7/7/8 | 9/7/7/8/8 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [5. Assess](critiques/5_assess/) | 8/6/6/7/7 · 1 blocking | 9/7/6/8/7 | 7/6/6/7/6 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [6. Scoring and Deployment](critiques/6_scoring_deployment/) | 7/6/6/6/7 | 8/6/6/7/7 | 9/4/5/7/7 · 1 blocking | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [Whole notebook](critiques/0_notebook/) | 9/7/8/7/7 | 9/8/7/8/7 | 9/8/8/8/7 | stopped after 3 rounds, open issues | final version (r4_input.md) |

Scores are methodology coverage / technical soundness / evidence & reasoning / goal alignment & insight / clarity & accessibility, each out of 10 (rubric: [`critic/rubric_scales.md`](../critic/rubric_scales.md)). A phase passes when all five are ≥ 8, there are no blocking issues, the verifier finds no false "fixed" claims, and at least 2 rounds were run (maximum 3).
<!-- critique-status:end -->

## Links

- Medium article: [Will it rain tomorrow? A SEMMA project](https://medium.com/@arda_58979/will-it-rain-tomorrow-a-semma-project-a2022f509ee9)
- YouTube walkthrough: [Link to be added]
