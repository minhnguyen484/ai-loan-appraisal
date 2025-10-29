
# PoC pipeline script - synthetic loan application
# Steps:
# 1. Load synthetic CSV
# 2. Feature engineering
# 3. Train a RandomForest classifier to predict decline (label_decline)
# 4. Save model.pkl and a small metrics report
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
import joblib
import os

DATA_CSV = "synthetic_loan_applications_10000.csv"
OUT_DIR = "poc_outputs"
os.makedirs(OUT_DIR, exist_ok=True)

df = pd.read_csv(DATA_CSV)
# Feature engineering
df['debt_to_income'] = (df['existing_debt_vnd'] + df['loan_amount_vnd']) / (df['monthly_income_vnd']*12 + 1)
df['expense_ratio'] = df['monthly_expenses_vnd'] / (df['monthly_income_vnd'] + 1)
# select features
features = ['monthly_income_vnd', 'existing_debt_vnd', 'loan_amount_vnd', 'credit_score', 'cic_score', 'years_employed', 'dti', 'debt_to_income', 'expense_ratio']
X = df[features].fillna(0)
y = df['label_decline']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
clf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)
y_prob = clf.predict_proba(X_test)[:,1]

# metrics
report = classification_report(y_test, y_pred, output_dict=True)
auc = roc_auc_score(y_test, y_prob)
import json
with open(os.path.join(OUT_DIR, "metrics.json"), "w") as f:
    json.dump({"classification_report": report, "roc_auc": auc}, f, indent=2)

# save model
joblib.dump(clf, os.path.join(OUT_DIR, "model.pkl"))

print("Training complete. Metrics saved to", os.path.join(OUT_DIR, "metrics.json"))
