import pandas as pd

df = pd.read_csv("data/sensor_data.csv")

latest = df.iloc[-1]

soil = latest["Soil_Moisture"]
temp = latest["Temperature"]
humidity = latest["Humidity"]
water = latest["Water_Level"]

score = 100

if soil < 30:
    score -= 25

if temp > 35:
    score -= 15

if humidity < 40:
    score -= 15

if water < 20:
    score -= 20

score = max(score, 0)

status = "Healthy"

if score < 80:
    status = "Warning"

if score < 50:
    status = "Critical"

print(f"Farm Health Score: {score}")
print(f"Farm Status: {status}")