# -*- coding: utf-8 -*-


import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report, confusion_matrix, roc_curve, auc
import matplotlib.pyplot as plt
import seaborn as sns

# Load your dataset
df = pd.read_excel(r'C:\Users\HP\Desktop\hanga hubs\data science\class project\monkeypox\scrapped data\rest_world.xlsx')

# Preprocess the data
df['date'] = pd.to_datetime(df['date'])
df.set_index('date', inplace=True)

# Feature Engineering: Encode the 'location' column
label_encoder = LabelEncoder()
df['location_encoded'] = label_encoder.fit_transform(df['location'])

# Define features and target
features = df[['location_encoded', 'total_cases', 'total_deaths']]
target = (df['new_cases'] > 0).astype(int)  # Binary target: 1 if new cases > 0, else 0

# Impute missing values if any
imputer = SimpleImputer(strategy='mean')
features = imputer.fit_transform(features)

# Split the data
X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)

# Standardize the features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train the Logistic Regression model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Save the model and scaler for later use
import joblib
joblib.dump(model, 'logistic_model.pkl')
joblib.dump(scaler, 'scaler.pkl')
joblib.dump(label_encoder, 'label_encoder.pkl')

print(model.intercept_)
