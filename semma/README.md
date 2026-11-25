# Project 2: SEMMA, Rain Tomorrow in Australia

**Methodology:** SEMMA (Sample, Explore, Modify, Model, Assess), developed by SAS Institute for SAS Enterprise Miner
**Dataset:** [Rain in Australia](https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package), the `weatherAUS` data from the rattle R package. Source: Australian Bureau of Meteorology. 145,460 daily observations from 49 weather stations, November 2007 to June 2017. It rained on 21.9% of the following days. See [`data/`](data/).
**Analysis goal:** Predict whether it will rain tomorrow (more than 1 mm) at a station, using that station's observations today. The model has to beat the simple persistence rule "rain tomorrow if it rained today". That rule is already informative: it rains on 45.8% of days after a rainy day, against 15.1% after a dry one. Models are assessed the way SAS assesses them: ROC/AUC, Gini, KS, and lift and captured response by decile.
**Notebook:** [`semma_rain_australia.ipynb`](semma_rain_australia.ipynb) · [Open in Colab](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/semma/semma_rain_australia.ipynb)

## Phase checklist

The Python steps mirror SAS Enterprise Miner nodes. A SAS demo (SAS OnDemand for Academics / SAS Viya for Learners) will be added if a trial is available.

| Step | Sub-tasks | SAS Enterprise Miner nodes | Python equivalent | Status |
|---|---|---|---|---|
| **Sample** | Define the target and input roles; drop rows with no target; design the partition so that neighbouring days don't leak across it (time-ordered split, every station in every partition); check that each partition is representative | Input Data, Sample, Data Partition (a time-based split needs a SAS Code or Filter step) | `pandas`, time-ordered split by `Date` | 🟡 data loads, partition pending |
| **Explore** | Distribution of each input; rain rate by input, station and season; correlations (e.g. 9am vs 3pm readings); missing-data patterns by station; first variable screening | StatExplore, Graph Explore, MultiPlot, Variable Clustering, Variable Selection | `describe`, seaborn plots, missingness heatmaps, mutual information | ⬜ |
| **Modify** | Handle variables that some stations never record; impute the rest; encode the 16-point wind directions; transform skewed inputs (`Rainfall`, `Evaporation`); derive physical features (pressure change, humidity change, daily temperature range, season) | Impute, Replacement, Transform Variables, Interactive Grouping, Drop | `SimpleImputer`, missing-value indicators, sin/cos encoding, `ColumnTransformer` | ⬜ |
| **Model** | Persistence baseline; several candidate models fitted on the training partition and tuned on validation | Regression, Decision Tree, Neural Network, Gradient Boosting | `LogisticRegression`, `DecisionTreeClassifier`, `MLPClassifier`, `HistGradientBoostingClassifier` | ⬜ |
| **Assess** | Compare models on validation: ROC/AUC, Gini, KS, misclassification; lift and cumulative captured response by decile; calibration; performance by station; champion model on the test period against the persistence baseline; limitations | Model Comparison, Cutoff, Score | `roc_auc_score`, custom lift/KS tables, `calibration_curve` | ⬜ |
| *Deployment (beyond SEMMA)* | Export the scoring pipeline; score a new day's observations | Score node / Score Code Export | `joblib` pipeline + scoring script/app | ⬜ |

Legend: ⬜ not started · 🟡 in progress · ✅ done

## Known data issues to address

- **Variables missing for entire stations:** some stations never record some variables. Sunshine is never recorded at 19 of the 49 stations, Evaporation at 16, Cloud cover at 12, Pressure at 4 and wind gust direction at 2. Overall missing rates are Sunshine 48%, Evaporation 43%, Cloud3pm 41%, Cloud9am 38% and Pressure 10%. Imputing these with a global mean would invent readings that never existed.
- **Missing target:** 2.2% of rows have no `RainTomorrow` value.
- **Uneven coverage:** stations join at different times, up to March 2013. 2007 has only 61 rows and 2017 covers only half a year.
- **Correlated neighbouring days:** a random train/test split would put consecutive days of the same station on both sides, which inflates scores.
- **Skew:** `Rainfall` is mostly 0, with a maximum of 371 mm.

An optional further check: the current rattle package extends `weatherAUS` to January 2026. Those later observations could serve as a genuine out-of-time test of the final model.

## Critique log

Critique rounds for each step are saved in [`critiques/`](critiques/). The process is described in [`../critic/`](../critic/).

| Step | Round 1 | Round 2 | Round 3 | Final |
|---|---|---|---|---|
| Sample | | | | |
| Explore | | | | |
| Modify | | | | |
| Model | | | | |
| Assess | | | | |

## Links

- Medium article: [Link to be added]
- YouTube walkthrough: [Link to be added]
