# Project 2: SEMMA, Bank Marketing Campaign Propensity

**Methodology:** SEMMA (Sample, Explore, Modify, Model, Assess), developed by SAS Institute for SAS Enterprise Miner
**Dataset:** [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) (UCI, Moro et al. 2014), `bank-additional-full.csv`. 41,188 phone calls from a Portuguese bank, 20 inputs, 11.3% subscribed.
**Analysis goal:** Score clients by how likely they are to subscribe to a term deposit, so the next campaign calls the most promising clients first. The model is assessed the way SAS propensity models are: ROC/AUC, Gini, KS and cumulative captured response (lift) by decile.
**Notebook:** [`semma_bank_marketing.ipynb`](semma_bank_marketing.ipynb) · [Open in Colab](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/semma/semma_bank_marketing.ipynb)

> **Leakage note:** the `duration` column (call length) is only known after the call ends. The dataset authors say it should be dropped from a realistic predictive model. It is kept for exploration only.

## Phase checklist

The Python steps mirror SAS Enterprise Miner nodes. A SAS demo (SAS OnDemand for Academics / SAS Viya for Learners) will be added if a trial is available.

| Step | Sub-tasks | SAS Enterprise Miner nodes | Python equivalent | Status |
|---|---|---|---|---|
| **Sample** | Define the target and input roles; check that the sample represents the population; stratified train/validation/test partition | Input Data, Sample, Data Partition | `pandas`, `train_test_split(stratify=...)` | 🟡 data loads, partition pending |
| **Explore** | Univariate distributions; target rate by variable; correlations and associations; missing values ("unknown"), outliers; first variable screening | StatExplore, Graph Explore, MultiPlot, Variable Clustering, Variable Selection | `describe`, seaborn plots, Cramér's V, mutual information | ⬜ |
| **Modify** | Impute or recode "unknown"; cap outliers; transform skewed inputs; bin/group levels; encode categoricals; derive features; drop leaky variables | Impute, Replacement, Transform Variables, Interactive Grouping, Drop | `SimpleImputer`, `KBinsDiscretizer`, `OneHotEncoder`, `ColumnTransformer` | ⬜ |
| **Model** | Fit several candidate models on the training partition; tune on validation | Regression (stepwise), Decision Tree, Neural Network, Gradient Boosting | `LogisticRegression`, `DecisionTreeClassifier`, `MLPClassifier`, `HistGradientBoostingClassifier` | ⬜ |
| **Assess** | Compare models on validation and test: ROC/AUC, Gini, KS, lift and cumulative captured response by decile, misclassification; choose the champion model; state its limitations | Model Comparison, Score, Cutoff | `roc_auc_score`, custom lift/KS tables | ⬜ |
| *Deployment (beyond SEMMA)* | Export the scoring pipeline; batch-score new clients | Score node / Score Code Export | `joblib` pipeline + scoring script/app | ⬜ |

Legend: ⬜ not started · 🟡 in progress · ✅ done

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
