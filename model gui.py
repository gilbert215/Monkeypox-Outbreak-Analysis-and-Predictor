# -*- coding: utf-8 -*-


import tkinter as tk
from tkinter import messagebox
import joblib
import numpy as np

# Load the trained model, scaler, and label encoder
model = joblib.load('logistic_model.pkl')
scaler = joblib.load('scaler.pkl')
label_encoder = joblib.load('label_encoder.pkl')

# Function to predict the probability of being a monkeypox patient
def predict_probability(location):
    try:
        location_encoded = label_encoder.transform([location])[0]
        features = np.array([[location_encoded, 0, 0]])  # Dummy values for other features
        features_scaled = scaler.transform(features)
        probability = model.predict_proba(features_scaled)[0, 1]
        return probability
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return None

# Function to handle the prediction button click
def on_predict():
    location = entry_location.get()
    if location:
        probability = predict_probability(location)
        if probability is not None:
            messagebox.showinfo("Prediction", f"Probability of being a monkeypox patient: {probability:.2f}")
    else:
        messagebox.showwarning("Input Error", "Please enter a location.")

# Create the Tkinter GUI
root = tk.Tk()
root.title("Monkeypox Probability Predictor")

label_location = tk.Label(root, text="Enter Location:")
label_location.pack(pady=10)

entry_location = tk.Entry(root)
entry_location.pack(pady=10)

button_predict = tk.Button(root, text="Predict", command=on_predict)
button_predict.pack(pady=20)

root.mainloop()

