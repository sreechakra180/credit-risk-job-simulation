# Delinquency Classifier - Credit Risk ML Pipeline

A financial risk analytics and classification model predicting credit card delinquencies, deploying SMOTE class balancing and XGBoost modeling.

# Overview
Financial institutions struggle to identify customer credit card delinquencies early because transaction records are highly unbalanced, with default cases representing only a tiny fraction of total accounts. Machine learning models trained on unbalanced datasets default to predicting the majority class, missing high-risk cases. `Delinquency Classifier` implements a machine learning pipeline that applies SMOTE (Synthetic Minority Over-sampling Technique) to balance datasets and evaluates Random Forest and XGBoost classifiers to predict delinquencies, improving risk detection.

# Core Engineering Highlights
* **SMOTE Over-sampling Pipeline**: Addresses class imbalance by generating synthetic minority-class vectors before model training.
* **XGBoost Risk Modeling**: Builds and tunes gradient boosting classifiers to maximize recall on delinquent accounts.
* **Random Forest Benchmarking**: Compares Random Forest classifiers against XGBoost to evaluate metrics (Precision, Recall, ROC-AUC).
* **Exploratory Analytics Reports**: Includes detailed data analysis summaries mapping risk factors and feature importances.

# What Makes This Project Different
This project focuses on model auditing for financial operations. Instead of optimizing for overall accuracy, it optimizes for **Recall** on minority classes (the delinquent accounts), minimizing financial loss for the lender. The pipeline uses cross-validation splits to verify that synthetic samples do not leak into evaluation folds.

# System Architecture
```mermaid
graph TD
    Raw[Raw Account Data] --> |Data Cleansing| Processed[Cleaned Data]
    Processed --> |Feature Scaling| Scaled[Scaled Data]
    Scaled --> |SMOTE Ingestion| Balanced[Balanced Training Data]
    Balanced --> |Model Training| XGBoost[XGBoost Classifier]
    XGBoost --> |Metrics Auditing| Evaluation[Evaluation Matrix]
```
* **ETL Pipeline**: Cleans, scales, and prepares account histories.
* **SMOTE Engine**: Synthesizes minority risk profiles.
* **Inference Core**: Trained XGBoost weights forecasting customer defaults.

# Tech Stack & Engineering Rationale
* **Python** -> Rapid modeling and standard data science libraries.
* **XGBoost** -> High-performance gradient boosted trees for tabular prediction.
* **Imbalanced-learn (SMOTE)** -> Specialized library for dataset balancing.
* **Pandas & Scikit-learn** -> Modular data manipulation and evaluation metrics.

# Engineering Challenges Solved
* **Overfitting from Synthetic Leakage**: Running SMOTE before cross-validation splitting causes data leakage, artificially inflating model accuracy. The pipeline solves this by implementing SMOTE within structured cross-validation pipelines (imblearn Pipeline), ensuring synthetic data is generated only on training folds and never on validation folds.

# Future Expansion
* **Deep Learning Classifiers**: Integrate PyTorch TabNet neural networks to benchmark tabular performance.
* **Real-time Scoring API**: Build a scoring endpoint to audit credit applications in real time.
* **SHAP Interpretability**: Implement SHAP (SHapley Additive exPlanations) to explain individual risk scores to regulators.

# Developer Notes
This project was focused on addressing class imbalance in credit datasets. Prototyping compared different resampling techniques, showing that gradient boosting combined with targeted over-sampling delivers optimal risk detection.
