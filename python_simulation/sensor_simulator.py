import pandas as pd
import random
from pathlib import Path
from datetime import datetime, timedelta

Path("data").mkdir(exist_ok=True)

records = []

start_time = datetime.now() - timedelta(hours=500)

soil = 80
temp = 28
humidity = 70
water = 100

for i in range(500):

    timestamp = start_time + timedelta(hours=i)

    soil -= random.uniform(0.2, 1.2)

    pump_status = "OFF"

    if soil < 30:
        pump_status = "ON"
        soil += random.uniform(25, 35)
        water -= random.uniform(5, 10)

    if water < 20:
        water = 100

    temp += random.uniform(-1.5, 1.5)
    temp = max(22, min(40, temp))

    humidity += random.uniform(-2, 2)
    humidity = max(40, min(90, humidity))

    light = random.randint(300, 1000)

    records.append({
        "Timestamp": timestamp,
        "Soil_Moisture": round(soil, 2),
        "Temperature": round(temp, 2),
        "Humidity": round(humidity, 2),
        "Light_Intensity": light,
        "Water_Level": round(water, 2),
        "Pump_Status": pump_status
    })

df = pd.DataFrame(records)

df.to_csv(
    "data/sensor_data.csv",
    index=False
)

print("Realistic sensor data generated.")