import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# STEP 1: Load Data
df = pd.read_excel("Book1.xlsx")

# STEP 2: Clean categorical values
df["Employment_Status"] = df["Employment_Status"].replace({"EMP": "Employed"})

# Encode payment history
payment_map = {"On-time": 0, "Late": 1, "Missed": 2}
payment_cols = ["Month_1", "Month_2", "Month_3", "Month_4", "Month_5", "Month_6"]
for col in payment_cols:
    df[col] = df[col].map(payment_map)

# STEP 3: Feature Engineering
df["Avg_Payment_Score"] = df[payment_cols].mean(axis=1)

# STEP 4: Define Features and Target
features = ['Credit_Utilization', 'Credit_Score', 'Missed_Payments',
            'Debt_to_Income_Ratio', 'Avg_Payment_Score']
X = df[features]
y = df["Delinquent_Account"]

# STEP 5: Handle Missing Values
imputer = SimpleImputer(strategy='median')
X_imputed = imputer.fit_transform(X)

# STEP 6: Train-Test Split and Scaling
X_train, X_test, y_train, y_test = train_test_split(X_imputed, y, test_size=0.3, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# STEP 7: Train Model
model = LogisticRegression()
model.fit(X_train_scaled, y_train)

# STEP 8: Evaluate Model
y_pred = model.predict(X_test_scaled)
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Optional: Plot Confusion Matrix
sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, fmt="d", cmap="Blues")
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.tight_layout()
plt.show()

# STEP 9: Predict for all records
X_all_scaled = scaler.transform(imputer.transform(X))
df["Delinquency_Prob"] = model.predict_proba(X_all_scaled)[:, 1]

# STEP 10: Risk Segmentation
def risk_label(prob):
    if prob > 0.7:
        return "High Risk"
    elif prob > 0.3:
        return "Medium Risk"
    else:
        return "Low Risk"

df["Risk_Segment"] = df["Delinquency_Prob"].apply(risk_label)

# STEP 11: Export Results
df.to_csv("customer_risk_segmentation.csv", index=False)
print("\n✔ File saved: customer_risk_segmentation.csv")
