# 🌱 IoT-Enabled Smart Agriculture Monitoring System

## 📌 Project Overview

The IoT-Enabled Smart Agriculture Monitoring System is a smart farming solution designed to monitor environmental conditions in real time and automate irrigation decisions.

The system collects data from sensors such as:

* Soil Moisture Sensor
* DHT22 Temperature Sensor
* Humidity Sensor
* Water Level Sensor

The collected data is analyzed to determine farm health, generate alerts, and automate irrigation when soil moisture drops below a predefined threshold.

This project includes:

* ESP32-based IoT simulation using Wokwi
* Python-based sensor simulation
* Streamlit Dashboard
* Alert Generation System
* Data Logging
* Farm Health Analytics

---

## 🎯 Problem Statement

Traditional farming often relies on manual monitoring of environmental conditions.

This can lead to:

* Water wastage
* Delayed irrigation
* Crop stress
* Low productivity
* Poor resource utilization

This project addresses these challenges through automated monitoring and intelligent irrigation decisions.

---

## 🚀 Features

### IoT Monitoring

* Real-time temperature monitoring
* Real-time humidity monitoring
* Soil moisture monitoring
* Water level monitoring

### Automation

* Automatic irrigation decision making
* Pump ON/OFF control
* Dry soil detection

### Alerts

* Dry Soil Alert
* High Temperature Alert
* Low Water Level Alert

### Dashboard

* Live farm metrics
* Farm health score
* Analytics charts
* Alert center
* Report download

### Data Management

* CSV data logging
* Report generation
* Historical analysis

---

## 🏗 System Architecture

```text
Sensors
│
├── DHT22
├── Soil Moisture Sensor
├── Water Level Sensor
│
▼

ESP32 Controller
│
├── Data Collection
├── Threshold Logic
├── Alert Generation
├── Pump Control
│
▼

Dashboard & Analytics
│
├── Streamlit Dashboard
├── CSV Logging
├── Reports
└── Farm Health Analysis
```

---

## 🛠 Technology Stack

### Hardware / Simulation

* ESP32
* DHT22
* Soil Moisture Sensor (Potentiometer Simulation)
* Water Level Sensor (Potentiometer Simulation)
* Relay Module
* Wokwi Simulator

### Software

* Python
* Streamlit
* Pandas
* Plotly
* Arduino IDE

### Development Tools

* VS Code
* Git
* GitHub

---

## 📂 Project Structure

```text
IoT-Smart-Agriculture-Monitoring-System/
│
├── arduino_code/
│   └── smart_agriculture.ino
│
├── python_simulation/
│   ├── sensor_simulator.py
│   ├── alerts.py
│   ├── analytics.py
│   ├── analytics_engine.py
│   └── recommendations.py
│
├── dashboard/
│   ├── dashboard.py
│   └── assets/
│       └── logo.png
│
├── data/
│   ├── sensor_data.csv
│   └── alerts.csv
│
├── outputs/
│   ├── logs/
│   └── reports/
│       └── farm_health_report.txt
│
├── circuit_diagram/
│   └── wokwi_circuit.png
│
├── docs/
│   └── architecture_diagram.txt
│
├── images/
│   ├── charts/
│   └── screenshots/
│
├── README.md
├── requirements.txt
├── main.py
└── .gitignore
```

---

## ⚙ Installation

### Clone Repository

```bash
git clone <repository-url>
cd IoT-Smart-Agriculture-Monitoring-System
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Python Simulation

```bash
python python_simulation/sensor_simulator.py
```

Generate alerts:

```bash
python python_simulation/alerts.py
```

---

## 📊 Running Dashboard

```bash
streamlit run dashboard/dashboard.py
```

Dashboard Features:

* Live Farm Metrics
* Farm Health Score
* Alert Center
* Weather Widget
* Analytics Charts
* Report Download

---

## 🔌 ESP32 Wokwi Simulation

Components:

* ESP32
* DHT22
* Soil Moisture Sensor
* Water Level Sensor
* Relay Module

Functions:

* Reads environmental conditions
* Detects dry soil
* Controls irrigation pump
* Generates alerts

---

## 📸 Project Screenshots

### Full System

images/screenshots/full_system.png

### DHT22 Sensor Monitoring

images/screenshots/esp32_dht22_working.png

### Soil Moisture Monitoring

images/screenshots/soil_sensor_working.png

### Pump OFF State

images/screenshots/pump_off.png

### Pump ON State

images/screenshots/pump_on.png

---

## 📈 Results

The system successfully:

* Monitored environmental conditions
* Detected dry soil conditions
* Generated automated alerts
* Simulated irrigation control
* Logged sensor data
* Visualized farm health metrics

---

## 🔮 Future Improvements

* MQTT Integration
* ThingSpeak Integration
* Blynk Mobile Dashboard
* AI-based Crop Recommendation
* Weather API Integration
* Cloud Data Storage
* Mobile Application

---

## 🎓 Learning Outcomes

Through this project I learned:

* IoT System Design
* Embedded Systems Programming
* ESP32 Development
* Sensor Integration
* Dashboard Development
* Data Analytics
* Automation Logic
* Git & GitHub Workflow

---

## 👨‍💻 Author

Developed as part of an IoT Smart Agriculture Monitoring System project using ESP32, Python, Streamlit, and Wokwi Simulation.
