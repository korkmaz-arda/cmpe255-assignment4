# CMPE 255 - Assignment 4: Data Science Methodologies

This repository contains my work for CMPE 255 Assignment 4: three end-to-end data science projects, each following one data mining methodology from start to finish.

> **Status:** work in progress. The structure, project plans, LLM critic workflow and starter Colab notebooks are in place. Analysis, deployment, articles and videos are being added.

## Projects

| Methodology | Folder | Dataset | Problem |
|---|---|---|---|
| **CRISP-DM** | [`crisp-dm/`](crisp-dm/) | [Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) (IBM sample data, 7,043 customers) | Predict which customers will churn, so retention offers reach the right people |
| **SEMMA** | [`semma/`](semma/) | [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) (UCI, 41,188 calls) | Predict which clients will subscribe to a term deposit (campaign propensity model) |
| **KDD** | [`kdd/`](kdd/) | [Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) (ULB, 284,807 transactions) | Discover patterns that separate fraudulent from legitimate transactions (anomaly detection under extreme class imbalance) |

Each project folder has its own README with a phase-by-phase checklist, a Colab notebook, and a `critiques/` folder that logs the LLM critique rounds for every phase.

## Deliverables

| Deliverable | CRISP-DM | SEMMA | KDD |
|---|---|---|---|
| Colab notebook | [Notebook](crisp-dm/crisp_dm_telco_churn.ipynb) | [Notebook](semma/semma_bank_marketing.ipynb) | [Notebook](kdd/kdd_credit_card_fraud.ipynb) |
| Open in Colab | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/crisp-dm/crisp_dm_telco_churn.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/semma/semma_bank_marketing.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/kdd/kdd_credit_card_fraud.ipynb) |
| Final report | To be added | To be added | To be added |
| Deployment | To be added | To be added | To be added |
| Medium article | [Link to be added] | [Link to be added] | [Link to be added] |
| YouTube walkthrough | [Link to be added] | [Link to be added] | [Link to be added] |

## LLM critique workflow

Every phase of every project is drafted, then reviewed by an LLM critic over several revision rounds. The critic is prompted as a world-renowned authority on the methodology. The prompt templates and the logging format are in [`critic/`](critic/). All LLM-generated code is reviewed and run by hand before it goes into a notebook.

## Repository layout

```
.
├── README.md
├── requirements.txt
├── critic/                 # Critic persona prompts and review process
├── crisp-dm/               # Project 1: CRISP-DM, Telco Customer Churn
│   ├── README.md
│   ├── crisp_dm_telco_churn.ipynb
│   └── critiques/
├── semma/                  # Project 2: SEMMA, Bank Marketing
│   ├── README.md
│   ├── semma_bank_marketing.ipynb
│   └── critiques/
└── kdd/                    # Project 3: KDD, Credit Card Fraud
    ├── README.md
    ├── kdd_credit_card_fraud.ipynb
    └── critiques/
```

## Running the notebooks

Each notebook downloads its own data, so no Kaggle account is needed. Open it in Colab with the badge above and run all cells. To run locally:

```bash
pip install -r requirements.txt
jupyter lab
```
