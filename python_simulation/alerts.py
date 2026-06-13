import pandas as pd
from pathlib import Path

# Create data folder if needed
Path("data").mkdir(exist_ok=True)

# Load sensor data
df = pd.read_csv("data/sensor_data.csv")

alerts = []

for _, row in df.iterrows():

    # Soil Moisture Alert
    if row["Soil_Moisture"] < 30:
        alerts.append({
            "Alert": "Dry Soil",
            "Severity": "CRITICAL"
        })

    # Temperature Alert
    elif row["Temperature"] > 35:
        alerts.append({
            "Alert": "High Temperature",
            "Severity": "WARNING"
        })

    # Water Level Alert
    elif row["Water_Level"] < 20:
        alerts.append({
            "Alert": "Low Water Level",
            "Severity": "CRITICAL"
        })

alerts_df = pd.DataFrame(alerts)

alerts_df.to_csv(
    "data/alerts.csv",
    index=False
)

print("✅ Smart alerts generated successfully!")