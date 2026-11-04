# Project 3: KDD, Credit Card Fraud Pattern Discovery

**Methodology:** KDD (Knowledge Discovery in Databases), following Fayyad, Piatetsky-Shapiro and Smyth (1996)
**Dataset:** [Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) (Worldline and ULB Machine Learning Group). 284,807 card transactions from two days in September 2013, of which 492 are fraud (0.17%). Inputs are `Time`, `Amount` and 28 PCA-anonymised features `V1`–`V28`.
**Knowledge goal:** Find patterns that separate fraudulent from legitimate transactions, with and without labels. Turn them into a detector that ranks transactions for review, judged by precision-recall (AUPRC) and by the cost of missed fraud versus false alarms.
**Notebook:** [`kdd_credit_card_fraud.ipynb`](kdd_credit_card_fraud.ipynb) · [Open in Colab](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/kdd/kdd_credit_card_fraud.ipynb)

## Phase checklist

The KDD process is iterative: any step can loop back to an earlier one. The five core stages, Selection → Preprocessing → Transformation → Data Mining → Interpretation/Evaluation, sit inside Fayyad's nine steps.

| # | Fayyad step | KDD stage | Planned work | Status |
|---|---|---|---|---|
| 1 | Understand the application domain, prior knowledge and goals | (Prerequisite) | Fraud domain background, costs of errors, what the PCA features mean and don't mean | ⬜ |
| 2 | Create a target dataset | **Selection** | Select the data and the time window; document the source and its limits | 🟡 data loads, write-up pending |
| 3 | Data cleaning and preprocessing | **Preprocessing** | Duplicates, missing values, outliers in `Amount`, time ordering | ⬜ |
| 4 | Data reduction and projection | **Transformation** | Scale `Time`/`Amount`, derive hour-of-day, handle imbalance (class weights, undersampling), 2-D projections for visual discovery | ⬜ |
| 5 | Match the goals to a data mining method | Data Mining | Unsupervised anomaly detection vs. supervised classification | ⬜ |
| 6 | Choose algorithms and hypotheses | Data Mining | Isolation Forest, LOF; logistic regression, gradient boosting | ⬜ |
| 7 | Data mining | **Data Mining** | Fit models using a time-ordered validation split | ⬜ |
| 8 | Interpret the mined patterns | **Interpretation/Evaluation** | AUPRC, precision@k, cost curves; feature importance and SHAP-style explanations; which patterns are new knowledge | ⬜ |
| 9 | Act on the discovered knowledge | (Deployment) | Package the detector and its alert threshold; document the knowledge and how to monitor it | ⬜ |

Legend: ⬜ not started · 🟡 in progress · ✅ done

## Critique log

Critique rounds for each step are saved in [`critiques/`](critiques/). The process is described in [`../critic/`](../critic/).

| Stage | Round 1 | Round 2 | Round 3 | Final |
|---|---|---|---|---|
| Domain understanding | | | | |
| Selection | | | | |
| Preprocessing | | | | |
| Transformation | | | | |
| Data Mining | | | | |
| Interpretation/Evaluation | | | | |
| Using the knowledge | | | | |

## Links

- Medium article: [Link to be added]
- YouTube walkthrough: [Link to be added]
