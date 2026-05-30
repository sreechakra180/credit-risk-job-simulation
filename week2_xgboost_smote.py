import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE
from xgboost import XGBClassifier
from sklearn.pipeline import Pipeline

# === Load Dataset ===
df = pd.read_excel("Book1.xlsx")
df["Employment_Status"] = df["Employment_Status"].replace({"EMP": "Employed"})

# Encode Payment History
payment_map = {"On-time": 0, "Late": 1, "Missed": 2}
payment_cols = ["Month_1", "Month_2", "Month_3", "Month_4", "Month_5", "Month_6"]
for col in payment_cols:
    df[col] = df[col].map(payment_map)

df["Avg_Payment_Score"] = df[payment_cols].mean(axis=1)

# Features and Target
features = ['Credit_Utilization', 'Credit_Score', 'Missed_Payments',
            'Debt_to_Income_Ratio', 'Avg_Payment_Score']
X = df[features]
y = df["Delinquent_Account"]

# Impute Missing
imputer = SimpleImputer(strategy='median')
X_imputed = imputer.fit_transform(X)

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X_imputed, y, test_size=0.3, random_state=42)

# === SMOTE Oversampling ===
smote = SMOTE(random_state=42)
X_resampled, y_resampled = smote.fit_resample(X_train, y_train)

# === XGBoost Pipeline ===
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("xgb", XGBClassifier(use_label_encoder=False, eval_metric='logloss', random_state=42))
])
pipeline.fit(X_resampled, y_resampled)

# === Predict and Evaluate ===
y_pred = pipeline.predict(X_test)
y_proba = pipeline.predict_proba(X_test)[:, 1]
print("\n📊 Classification Report:\n", classification_report(y_test, y_pred))
print(f"🎯 AUC Score: {roc_auc_score(y_test, y_proba):.2f}")

# Confusion Matrix
conf_matrix = confusion_matrix(y_test, y_pred)
sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues')
plt.title("Confusion Matrix - XGBoost with SMOTE")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.tight_layout()
plt.savefig("D:/projects/TATA INTERSHIP/xgb_smote_confusion_matrix.png")
plt.close()

# === Predict on All Data ===
X_all_scaled = pipeline.named_steps['scaler'].transform(imputer.transform(X))
df["Delinquency_Prob_XGB"] = pipeline.predict_proba(X_all_scaled)[:, 1]

def label_risk(prob):
    if prob > 0.7:
        return "High Risk"
    elif prob > 0.3:
        return "Medium Risk"
    else:
        return "Low Risk"

df["Risk_Segment_XGB"] = df["Delinquency_Prob_XGB"].apply(label_risk)

# Save output
df.to_csv("D:/projects/TATA INTERSHIP/customer_risk_segmentation_xgb.csv", index=False)
print("✅ Output saved: customer_risk_segmentation_xgb.csv")
