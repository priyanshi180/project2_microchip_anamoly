import pandas as pd
from sklearn.ensemble import IsolationForest

# Load dataset
df = pd.read_csv("sensor_data.csv")

# Train Isolation Forest model
model = IsolationForest(contamination=0.05, random_state=42)
df['anomaly'] = model.fit_predict(df)

# Save anomalies to CSV
anomalies = df[df['anomaly'] == -1]
anomalies.to_csv("anomalies.csv", index=False)
print(f"Anomalies saved to anomalies.csv, total: {len(anomalies)}")
