import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from streamlit_autorefresh import st_autorefresh

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AgriSense AI",
    page_icon="🌱",
    layout="wide"
)

# Auto Refresh Every 5 Seconds
st_autorefresh(
    interval=5000,
    key="farm_dashboard_refresh"
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.stApp{
    background-color:#0E1117;
}

/* Hero Banner */
.hero {
    background: linear-gradient(
        90deg,
        #2EA043,
        #1F6FEB
    );
    padding:25px;
    border-radius:20px;
    margin-bottom:20px;
}

/* Cards */
[data-testid="metric-container"]{
    background-color:#161B22;
    border:1px solid #2EA043;
    padding:15px;
    border-radius:15px;
}

/* Sidebar */
[data-testid="stSidebar"]{
    background-color:#161B22;
}

/* Tables */
[data-testid="stDataFrame"]{
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD FILES
# =====================================================

sensor_file = Path("data/sensor_data.csv")
alert_file = Path("data/alerts.csv")
report_file = Path("outputs/reports/farm_health_report.txt")

if not sensor_file.exists():

    st.error(
        "sensor_data.csv not found.\nRun sensor_simulator.py first."
    )

    st.stop()

df = pd.read_csv(sensor_file)

latest = df.iloc[-1]

soil = latest["Soil_Moisture"]
temp = latest["Temperature"]
humidity = latest["Humidity"]
water = latest["Water_Level"]

# =====================================================
# HEALTH SCORE
# =====================================================

health_score = 100

if soil < 30:
    health_score -= 25

if temp > 35:
    health_score -= 15

if humidity < 40:
    health_score -= 15

if water < 20:
    health_score -= 20

health_score = max(0, health_score)

# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🌱 AgriSense AI")

st.sidebar.markdown("""
Smart Agriculture Monitoring Platform
""")

st.sidebar.markdown("---")

st.sidebar.metric(
    "Farm Health",
    f"{health_score}/100"
)

st.sidebar.metric(
    "Records",
    len(df)
)

# =====================================================
# HERO SECTION
# =====================================================

st.markdown("""
<div class="hero">

<h1 style="color:white;font-size:60px;">
🌱 AgriSense AI
</h1>

<h3 style="color:white;">
Smart Agriculture Control Center
</h3>

<p style="color:white;">
Real-Time Monitoring • Automation • Analytics • IoT
</p>

</div>
""", unsafe_allow_html=True)

# =====================================================
# KPI CARDS
# =====================================================

st.markdown("## 📊 Live Farm Metrics")

k1, k2, k3, k4 = st.columns(4)

k1.metric(
    "🌱 Soil Moisture",
    f"{soil}%"
)

k2.metric(
    "🌡 Temperature",
    f"{temp}°C"
)

k3.metric(
    "💨 Humidity",
    f"{humidity}%"
)

k4.metric(
    "🚰 Water Level",
    f"{water}%"
)

# =====================================================
# HEALTH + STATUS
# =====================================================

left, right = st.columns([2,1])

with left:

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=health_score,
            title={"text":"Farm Health Score"},
            gauge={
                "axis":{"range":[0,100]},
                "bar":{"color":"green"},
                "steps":[
                    {
                        "range":[0,50],
                        "color":"#8B0000"
                    },
                    {
                        "range":[50,80],
                        "color":"#FFD700"
                    },
                    {
                        "range":[80,100],
                        "color":"#006400"
                    }
                ]
            }
        )
    )

    gauge.update_layout(
        template="plotly_dark",
        height=350
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

with right:

    st.markdown("## ⚙ System Status")

    st.success("🟢 Dashboard Online")
    st.success("🟢 Sensors Active")
    st.success("🟢 Data Logging")
    st.success("🟢 Analytics Running")

    st.markdown("---")

    if soil < 30:
        st.error("🔴 Pump Status : ON")
    else:
        st.success("🟢 Pump Status : OFF")

# =====================================================
# WEATHER WIDGET
# =====================================================

st.markdown("## 🌤 Weather Forecast")

w1, w2, w3 = st.columns(3)

w1.info("🌡 Forecast Temp : 30°C")
w2.info("💧 Humidity : 72%")
w3.info("🌧 Rain Chance : 35%")

# =====================================================
# ANALYTICS SUMMARY
# =====================================================

st.markdown("## 📈 Farm Analytics")

avg_soil = round(
    df["Soil_Moisture"].mean(),
    2
)

avg_temp = round(
    df["Temperature"].mean(),
    2
)

avg_humidity = round(
    df["Humidity"].mean(),
    2
)

total_alerts = 0

if alert_file.exists():
    total_alerts = len(
        pd.read_csv(alert_file)
    )

a1, a2, a3, a4 = st.columns(4)

a1.metric(
    "Average Soil",
    avg_soil
)

a2.metric(
    "Average Temp",
    avg_temp
)

a3.metric(
    "Average Humidity",
    avg_humidity
)

a4.metric(
    "Total Alerts",
    total_alerts
)

# =====================================================
# ALERT CENTER
# =====================================================

st.markdown("## 🚨 Alert Center")

if alert_file.exists():

    alerts_df = pd.read_csv(alert_file)

    critical_count = len(
        alerts_df[
            alerts_df["Severity"] == "CRITICAL"
        ]
    )

    warning_count = len(
        alerts_df[
            alerts_df["Severity"] == "WARNING"
        ]
    )

    c1, c2 = st.columns(2)

    c1.error(
        f"🔴 Critical Alerts : {critical_count}"
    )

    c2.warning(
        f"🟠 Warning Alerts : {warning_count}"
    )

    st.dataframe(
        alerts_df.tail(10),
        use_container_width=True
    )

# =====================================================
# CHARTS
# =====================================================

st.markdown("## 📊 Sensor Analytics")

c1, c2 = st.columns(2)

with c1:

    fig = px.line(
        df,
        x="Timestamp",
        y="Soil_Moisture",
        template="plotly_dark",
        title="Soil Moisture Trend"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with c2:

    fig = px.line(
        df,
        x="Timestamp",
        y="Temperature",
        template="plotly_dark",
        title="Temperature Trend"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

c3, c4 = st.columns(2)

with c3:

    fig = px.line(
        df,
        x="Timestamp",
        y="Humidity",
        template="plotly_dark",
        title="Humidity Trend"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with c4:

    fig = px.line(
        df,
        x="Timestamp",
        y="Water_Level",
        template="plotly_dark",
        title="Water Level Trend"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# RAW DATA
# =====================================================

with st.expander("📄 View Sensor Dataset"):

    st.dataframe(
        df,
        use_container_width=True
    )

# =====================================================
# DOWNLOAD REPORT
# =====================================================

if report_file.exists():

    with open(report_file, "r") as file:

        st.download_button(
            "📥 Download Farm Report",
            file.read(),
            "farm_health_report.txt"
        )

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "AgriSense AI © 2026 | Smart Agriculture Monitoring Platform"
)