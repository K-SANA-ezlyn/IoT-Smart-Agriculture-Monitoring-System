from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Create chart folder
Path("images/charts").mkdir(parents=True, exist_ok=True)

# Load data
df = pd.read_csv("data/sensor_data.csv")

charts = [
    ("Soil_Moisture", "soil_moisture.png"),
    ("Temperature", "temperature.png"),
    ("Humidity", "humidity.png"),
    ("Water_Level", "water_level.png")
]

for column, filename in charts:

    plt.figure(figsize=(10, 5))
    plt.plot(df[column], marker="o")
    plt.title(f"{column} Trend")
    plt.xlabel("Reading Number")
    plt.ylabel(column)
    plt.grid(True)

    plt.savefig(f"images/charts/{filename}")
    plt.close()

print("Charts generated successfully!")