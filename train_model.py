import pandas as pd
from sklearn.ensemble import IsolationForest
import pickle

# Load dataset
data = pd.read_csv("water_usage.csv")

# Example columns: flow_rate, duration, hour
X = data[["flow_rate", "duration", "hour"]]

# Train anomaly detection model
model = IsolationForest(contamination=0.05, random_state=42)
model.fit(X)

# Save model
pickle.dump(model, open("water_model.pkl", "wb"))

print("✅ Model trained and saved as water_model.pkl")