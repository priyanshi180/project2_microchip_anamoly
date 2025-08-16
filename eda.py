import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sensor_data.csv")
print("Data Summary:\n", df.describe())

# Plot sensor distributions
df.hist(bins=30, figsize=(10, 6))
plt.suptitle("Sensor Data Distributions")
plt.show()

# Correlation heatmap
import seaborn as sns
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
