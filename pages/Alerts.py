import streamlit as st
import json
import os

st.set_page_config(
    page_title="Alerts",
    layout="wide"
)

st.title(" Air Quality Alerts ")

FILE = "latest_data.json"

if not os.path.exists(FILE):
    st.warning("No sensor data available.")
    st.stop()

with open(FILE, "r") as f:
    data = json.load(f)

pm25 = data["pm25"]
pm10 = data["pm10"]
temperature = data["temperature"]
humidity = data["humidity"]
quality = data.get("quality", "UNKNOWN")


# -------------------------
# Summary
# -------------------------

st.subheader(" Alerts")

alerts = []

# PM2.5 Alerts
if pm25 > 55:
    alerts.append("Critical PM2.5")
elif pm25 > 35:
    alerts.append("High PM2.5")

# PM10 Alerts
if pm10 > 150:
    alerts.append("Critical PM10")
elif pm10 > 100:
    alerts.append("High PM10")

# Temperature Alerts
if temperature > 35:
    alerts.append("High Temperature")
elif temperature < 15:
    alerts.append("Low Temperature")

# Humidity Alerts
if humidity > 70:
    alerts.append("High Humidity")
elif humidity < 30:
    alerts.append("Low Humidity")

# Air Quality Alerts
if quality == "MODERATELY BAD":
    alerts.append("Moderately Bad Air Quality")
elif quality == "BAD":
    alerts.append("Bad Air Quality")

if len(alerts) == 0:
    st.success(" No critical alerts detected ")

# -------------------------
# Recommendations
# -------------------------

st.subheader(" Recommendations")

if "Critical PM2.5" in alerts:
    st.error(" Wear an N95 mask, avoid outdoor activities, and keep windows closed ")

elif "High PM2.5" in alerts:
    st.warning(" Sensitive individuals should reduce prolonged outdoor exposure ")

if "Critical PM10" in alerts:
    st.error(" Stay indoors as much as possible and avoid strenuous outdoor exercise ")

elif "High PM10" in alerts:
    st.warning(" Limit outdoor activities, especially for children and elderly people ")

if "High Temperature" in alerts:
    st.warning(" Stay hydrated, avoid direct sunlight, and remain in a cool environment ")

elif "Low Temperature" in alerts:
    st.info(" Wear warm clothing and maintain a comfortable indoor temperature ")

if "High Humidity" in alerts:
    st.warning(" Use a dehumidifier or improve ventilation to reduce moisture")

elif "Low Humidity" in alerts:
    st.info(" Use a humidifier and drink plenty of water to stay hydrated.")

if "Bad Air Quality" in alerts:
    st.error(" Air quality is hazardous. Avoid going outdoors, keep doors and windows closed, and use an air purifier if available")

elif "Moderately Bad Air Quality" in alerts:
    st.warning(" Air quality is unhealthy for sensitive groups. Reduce prolonged outdoor activities ")

elif "Good Air Quality" in alerts:
    st.success(" Air quality is good. Normal outdoor activities are safe ")

if len(alerts) == 0:
    st.success(" All environmental conditions are within the recommended range. No action is required ")