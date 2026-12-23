# Architecture: Credit Delinquency Prediction

## Overview

Lenders want to help customers before they miss payments, but first they need to know who is at risk. Tests whether customer data can predict missed loan payments.

## Diagram

```mermaid
flowchart LR
  n0["Customer data<br/><small>Book1.xlsx</small>"]
  n1["Features<br/><small>Payments, score, debt</small>"]
  n2["Logistic regression<br/><small>Baseline</small>"]
  n3["Random forest<br/><small>Week 2</small>"]
  n4["XGBoost with SMOTE<br/><small>Week 2</small>"]
  n5["Risk files<br/><small>CSV</small>"]
  n0 --> n1
  n1 --> n2
  n1 --> n3
  n1 --> n4
  n2 --> n5
  n3 --> n5
  n4 --> n5
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Baseline | `WEEK1 EDA.PY` | Logistic regression |
| Forest | `week2 forest model.py` | Random forest |
| XGBoost | `week2_xgboost_smote.py` | Balanced training |
| Report | `Business Summary Report by sree chakra reddy.pdf` | Summary |

## Data flow

1. Load and clean the data
2. Create payment features
3. Train three models
4. Check recall and AUC, not only accuracy
5. Save risk groups

## Key design decisions

- Three models show that the limit is the data, not the algorithm

## Limitations and current status

**Status:** Completed - live tested, with a negative result

- Virtual job simulation, not employment at the company
- No model finds any late payer in the test set (AUC 0.40 to 0.44)
- The risk CSV files are not reliable
- The risk file mixes training and test customers. On the 350 training rows the forest is perfect (AUC 1.0), on the 150 test rows it is worse than guessing (0.44)
