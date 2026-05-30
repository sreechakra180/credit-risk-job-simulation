# week2_forest_model.py

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

# === STEP 1: Load Data ===
df = pd.read_excel("Book1.xlsx")

# === STEP 2: Clean Data ===
df["Employment_Status"] = df["Employment_Status"].replace({"EMP": "Employed"})

# Convert categorical payment history to numeric
payment_map = {"On-time": 0, "Late": 1, "Missed": 2}
payment_cols = ["Month_1", "Month_2", "Month_3", "Month_4", "Month_5", "Month_6"]
for col in payment_cols:
    df[col] = df[col].map(payment_map)

# Create average payment score
df["Avg_Payment_Score"] = df[payment_cols].mean(axis=1)

# === STEP 3: Feature & Target Selection ===
features = ['Credit_Utilization', 'Credit_Score', 'Missed_Payments',
            'Debt_to_Income_Ratio', 'Avg_Payment_Score']
X = df[features]
y = df["Delinquent_Account"]

# === STEP 4: Impute Missing Values ===
imputer = SimpleImputer(strategy='median')
X_imputed = imputer.fit_transform(X)

# === STEP 5: Train/Test Split and Scale ===
X_train, X_test, y_train, y_test = train_test_split(X_imputed, y, test_size=0.3, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# === STEP 6: Train Random Forest Model ===
model = RandomForestClassifier(class_weight="balanced", random_state=42)
model.fit(X_train_scaled, y_train)

# === STEP 7: Predict and Evaluate ===
y_pred = model.predict(X_test_scaled)
y_proba = model.predict_proba(X_test_scaled)[:, 1]

# Metrics
print("\n📊 Classification Report:")
print(classification_report(y_test, y_pred))

print("🎯 AUC Score:")
print(f"{roc_auc_score(y_test, y_proba):.2f}")

print("🧮 Confusion Matrix:")
conf_matrix = confusion_matrix(y_test, y_pred)
print(conf_matrix)

# === STEP 8: Plot Confusion Matrix ===
plt.figure(figsize=(6, 5))
sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues')
plt.title("Confusion Matrix - Random Forest")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.tight_layout()
plt.savefig("D:/projects/TATA INTERSHIP/random_forest_confusion_matrix.png")
plt.close()

# === STEP 9: Predict on Full Dataset ===
X_all_scaled = scaler.transform(imputer.transform(X))
df["Delinquency_Prob"] = model.predict_proba(X_all_scaled)[:, 1]

def risk_label(prob):
    if prob > 0.7:
        return "High Risk"
    elif prob > 0.3:
        return "Medium Risk"
    else:
        return "Low Risk"

df["Risk_Segment"] = df["Delinquency_Prob"].apply(risk_label)

# === STEP 10: Save Final Output ===
output_path = "D:/projects/TATA INTERSHIP/customer_risk_random_forest.csv"
df.to_csv(output_path, index=False)
print(f"\n✅ Risk segmentation saved to: {output_path}")
print("📁 Confusion matrix saved to: random_forest_confusion_matrix.png")
