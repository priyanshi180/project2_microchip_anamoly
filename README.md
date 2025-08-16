# Microchip Sensor Anomaly Detection

This project simulates sensor data (temperature, pressure, humidity) from a microchip manufacturing process and detects anomalies that could affect yield.

## Project Structure
- `sensor_data.csv` : Synthetic dataset of sensor readings
- `eda.py` : Exploratory Data Analysis script
- `train_anomaly.py` : Isolation Forest model for anomaly detection
- `anomalies.csv` : Generated file containing detected anomalies

## Steps to Run
1. Install dependencies:
   ```bash
   pip install pandas matplotlib seaborn scikit-learn
   ```

2. Run EDA to visualize sensor behavior:
   ```bash
   python eda.py
   ```

3. Train anomaly detection model:
   ```bash
   python train_anomaly.py
   ```

4. Check `anomalies.csv` for flagged anomalies.

## Notes
- Uses Isolation Forest with contamination=0.05
- Anomalies are stored in `anomalies.csv`
