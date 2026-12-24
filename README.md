# Credit Delinquency Prediction

Tests whether customer data can predict missed loan payments.

<!-- demo:start -->
[![Watch the demo of Credit Delinquency Prediction](https://sreechakra180.github.io/project-videos/credit-risk-job-simulation/thumb.jpg)](https://sreechakra180.github.io/project-videos/credit-risk-job-simulation/)

**[Watch the video](https://sreechakra180.github.io/project-videos/credit-risk-job-simulation/)** (3:10, AI voice) · [Google Drive](https://drive.google.com/file/d/1TSi22cXNbuOkTUm2C6fRPjgHBDYwKiv_/view) · **[MP4 file](https://sreechakra180.github.io/project-videos/credit-risk-job-simulation/video.mp4)** · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - live tested, with a negative result
<!-- demo:end -->

## The problem

Lenders want to help customers before they miss payments, but first they need to know who is at risk.

## What it does

- 500 customer records
- Three models compared
- Risk groups saved as CSV
- Written analysis and plan

## How it works

```mermaid
flowchart LR
    n00["Customer data<br/>Book1.xlsx"]
    n10["Features<br/>Payments, score, debt"]
    n20["Logistic regression<br/>Baseline"]
    n21["Random forest<br/>Week 2"]
    n22["XGBoost with SMOTE<br/>Week 2"]
    n30["Risk files<br/>CSV"]
    n00 --> n10
    n10 --> n20
    n10 --> n21
    n10 --> n22
    n20 --> n30
    n21 --> n30
    n22 --> n30
```

| Part | Where | What it does |
|---|---|---|
| Baseline | `WEEK1 EDA.PY` | Logistic regression |
| Forest | `week2 forest model.py` | Random forest |
| XGBoost | `week2_xgboost_smote.py` | Balanced training |
| Report | `Business Summary Report by sree chakra reddy.pdf` | Summary |

## Design decisions

- Three models show that the limit is the data, not the algorithm

## Run it

```
pip install pandas scikit-learn xgboost imbalanced-learn openpyxl seaborn
python "week2 forest model.py"
```

## Built with

Python, pandas, scikit-learn, XGBoost, imbalanced-learn

## Known limits

- Virtual job simulation, not employment at the company
- No model finds any late payer in the test set (AUC 0.40 to 0.44)
- The risk CSV files are not reliable
