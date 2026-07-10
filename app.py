import streamlit as st
import json
import os
from datetime import datetime
from streamlit_autorefresh import st_autorefresh

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Intelligent Air Quality Monitoring System",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# AUTO REFRESH EVERY 2 SECONDS
# -----------------------------
st_autorefresh(interval=10000, key="refresh")

# -----------------------------
# LOAD LATEST DATA
# -----------------------------
filename = "latest_data.json"

if os.path.exists(filename):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
    except:
        data = {}
else:
    data = {}

# -----------------------------
# DEFAULT VALUES
# -----------------------------
pm25 = data.get("pm25", 0)
pm10 = data.get("pm10", 0)
temperature = data.get("temperature", 0)
humidity = data.get("humidity", 0)

# Read air quality directly from ESP32
status = data.get("quality", "UNKNOWN")


# -----------------------------
# TITLE
# -----------------------------
st.title("Intelligent Air Quality Monitoring System")

# -----------------------------
# METRICS
# -----------------------------
c1, c2 = st.columns(2)

c1.metric("PM2.5", pm25)
c2.metric("PM10", pm10)

c4, c5 = st.columns(2)

c4.metric("Temperature", f"{temperature} °C")
c5.metric("Humidity", f"{humidity} %")

st.divider()

# -----------------------------
# AIR QUALITY STATUS
# -----------------------------
if status == "GOOD":
    st.success("###  Current Air Quality : GOOD")

elif status == "MODERATELY GOOD":
    st.success("###  Current Air Quality : MODERATELY GOOD")

elif status == "MODERATE":
    st.warning("###  Current Air Quality : MODERATE")

elif status == "MODERATELY BAD":
    st.warning("###  Current Air Quality : MODERATELY BAD")

elif status == "BAD":
    st.error("###  Current Air Quality : BAD")

else:
    st.info("### Waiting for sensor data...")

# -----------------------------
# LAST UPDATED
# -----------------------------
if "time" in data:
    st.caption(f"Last Sensor Update : {data['time']}")
else:
    st.caption(f"Dashboard Refresh : {datetime.now().strftime('%H:%M:%S')}")

# -----------------------------
# RAW JSON (Optional)
# -----------------------------
with st.expander(" Live MQTT Data"):
    st.json(data)