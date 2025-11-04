# Predictive Analytics for Resource Allocation
# Dataset: Kaggle Breast Cancer Wisconsin Dataset
# Goal: Predict issue priority (high/medium/low) – for demo purposes, we'll simulate priorities
# Author: [Your Name]
# Date: [YYYY-MM-DD]

# --- Install Dependencies ---
# !pip install kagglehub[pandas-datasets] pandas scikit-learn

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
import kagglehub
from kagglehub import KaggleDatasetAdapter

# --- Load Dataset ---
df = kagglehub.load_dataset(
    KaggleDatasetAdapter.PANDAS,
    "uciml/breast-cancer-wisconsin-data"
)

# --- Preview Dataset ---
print("First 5 rows:")
display(df.head())

# --- Preprocessing ---

# Drop the ID column if present
if 'id' in df.columns:
    df = df.drop('id', axis=1)

# Encode diagnosis column ('M' -> 1, 'B' -> 0)
df['diagnosis'] = df['diagnosis'].map({'M': 1, 'B': 0})

# For demonstration: simulate a 'priority' column based on diagnosis and mean radius
# This is just an example of high/medium/low allocation
df['priority'] = np.where(df['diagnosis']==1, 'high', 'medium')
df['priority'] = np.where(df['radius_mean'] < df['radius_mean'].median(), 'low', df['priority'])

# Encode target labels
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
df['priority_encoded'] = le.fit_transform(df['priority'])

# Features and target
X = df.drop(['priority', 'priority_encoded', 'diagnosis'], axis=1)
y = df['priority_encoded']

# Split dataset (80% train / 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# --- Train Random Forest Classifier ---
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# --- Make Predictions ---
y_pred = rf_model.predict(X_test)

# --- Evaluate Performance ---
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average='weighted')

print(f"Random Forest Accuracy: {accuracy:.4f}")
print(f"Random Forest F1-score: {f1:.4f}")

# Optional: show feature importances
importances = pd.Series(rf_model.feature_importances_, index=X.columns)
importances = importances.sort_values(ascending=False)
print("\nFeature Importances:")
display(importances)
