import streamlit as st
import json
import os
import time
import pandas as pd
from datetime import datetime

try:
    from streamlit_autorefresh import st_autorefresh
    st_autorefresh(interval=10000, key="device_health_refresh")
except:
    pass

st.set_page_config(
    page_title="Device Health",
    layout="wide"
)

st.title("🔧 Device Health Monitor")

LATEST_FILE = "latest_data.json"
HISTORY_FILE = "sensor_history.csv"

# --------------------------------------------------
# Check if live sensor data is being received
# --------------------------------------------------

mqtt_connected = False
last_update_text = "No data"

if os.path.exists(LATEST_FILE):

    last_modified = os.path.getmtime(LATEST_FILE)
    age = time.time() - last_modified

    last_update_text = datetime.fromtimestamp(
        last_modified
    ).strftime("%d-%m-%Y %H:%M:%S")

    if age < 5:
        mqtt_connected = True

# --------------------------------------------------
# MQTT Status
# --------------------------------------------------

st.subheader("MQTT Status")

if mqtt_connected:
    st.success(" Connected")
else:
    st.error(" Disconnected")

st.caption(f"Last data received: {last_update_text}")

st.divider()

# --------------------------------------------------
# Sensor Health
# --------------------------------------------------

st.subheader("Sensor Status")

sensor_status = " Online" if mqtt_connected else " Offline"

col1, col2 = st.columns(2)

with col1:
    if mqtt_connected:
        st.success(f"PM2.5 Sensor   {sensor_status}")
        st.success(f"PM10 Sensor    {sensor_status}")
    else:
        st.error(f"PM2.5 Sensor   {sensor_status}")
        st.error(f"PM10 Sensor    {sensor_status}")

with col2:
    if mqtt_connected:
        st.success(f"Temperature Sensor   {sensor_status}")
        st.success(f"Humidity Sensor      {sensor_status}")
    else:
        st.error(f"Temperature Sensor   {sensor_status}")
        st.error(f"Humidity Sensor      {sensor_status}")

st.divider()

# --------------------------------------------------
# Storage
# --------------------------------------------------

st.subheader("Storage Status")

if os.path.exists(HISTORY_FILE):

    size = round(os.path.getsize(HISTORY_FILE)/1024,2)

    st.success(f"History File Available ({size} KB)")

else:

    st.error("History File Missing")

if os.path.exists(LATEST_FILE):

    st.success("Latest Sensor Data Available")

else:

    st.error("latest_data.json Missing")

st.divider()

# --------------------------------------------------
# Latest Reading
# --------------------------------------------------

st.subheader("Latest Sensor Reading")

if os.path.exists(LATEST_FILE):

    with open(LATEST_FILE) as f:
        data = json.load(f)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Temperature", f"{data['temperature']:.1f} °C")
    c2.metric("Humidity", f"{data['humidity']:.1f} %")
    c3.metric("PM2.5", f"{data['pm25']:.1f}")
    c4.metric("PM10", f"{data['pm10']:.1f}")

    st.json(data)

else:

    st.warning("No sensor data received.")

st.divider()

# --------------------------------------------------
# MQTT Broker
# --------------------------------------------------

st.subheader("MQTT Broker")

left, right = st.columns(2)

with left:

    st.info(f"""
**Broker**

broker.hivemq.com

**Port**

1883

**Protocol**

MQTT
""")

with right:

    st.info(f"""
**Topic**

tanvi/airquality

**Status**

{" Online" if mqtt_connected else " Offline"}
""")

st.divider()

# --------------------------------------------------
# Dashboard Components
# --------------------------------------------------

st.subheader("Dashboard Components")

publisher = " Running" if mqtt_connected else " Offline"
subscriber = " Running" if mqtt_connected else " Offline"
broker = " Online" if mqtt_connected else " Offline"
dashboard = " Active"
history = " Active" if os.path.exists(HISTORY_FILE) else " Missing"
json_storage = " Active" if os.path.exists(LATEST_FILE) else " Missing"

status = pd.DataFrame({

    "Component":[
        "ESP32 Publisher",
        "Python Subscriber",
        "MQTT Broker",
        "Dashboard",
        "History Logger",
        "JSON Storage"
    ],

    "Status":[
        publisher,
        subscriber,
        broker,
        dashboard,
        history,
        json_storage
    ]

})

st.dataframe(status, use_container_width=True)

st.divider()

# --------------------------------------------------
# System Summary
# --------------------------------------------------

st.subheader("System Summary")

if mqtt_connected:

    st.success(" Air Quality Monitoring System is operating normally.")

else:

    st.error(" No live sensor data is being received from the ESP32.")

st.caption(
    "Checked at: " +
    datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)