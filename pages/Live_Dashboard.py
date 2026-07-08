import streamlit as st
import json
import os
import pandas as pd
from datetime import datetime
from streamlit_autorefresh import st_autorefresh

st_autorefresh(interval=2000, key="refresh")

st.set_page_config(
    page_title="Live Dashboard",
    layout="wide"
)

# -----------------------
# CSS Styling
# -----------------------
st.markdown("""
<style>

.metric-card{
    background-color:#1f2937;
    padding:20px;
    border-radius:15px;
    border:1px solid #333;
    text-align:center;
}

.metric-title{
    color:#9CA3AF;
    font-size:18px;
}

.metric-value{
    font-size:36px;
    color:#00E5FF;
    font-weight:bold;
}

.status-card{
    background:#111827;
    padding:18px;
    border-radius:12px;
    border-left:6px solid #10B981;
}

</style>
""", unsafe_allow_html=True)

st.title(" Live Air Quality Dashboard")

# -----------------------
# Load Latest Data
# -----------------------

filename = "latest_data.json"

if os.path.exists(filename):

    with open(filename, "r") as f:
        data = json.load(f)

else:

    st.error("latest_data.json not found.")
    st.stop()

pm25 = data["pm25"]
pm10 = data["pm10"]
temperature = data["temperature"]
humidity = data["humidity"]

# -----------------------
# Air Quality Status (From ESP32)
# -----------------------

status = data.get("quality", "UNKNOWN")

if status == "GOOD":
    color = "#16a34a"          # Green

elif status == "MODERATELY GOOD":
    color = "#22c55e"          # Light Green

elif status == "MODERATE":
    color = "#eab308"          # Yellow

elif status == "MODERATELY BAD":
    color = "#f97316"          # Orange

elif status == "BAD":
    color = "#dc2626"          # Red

else:
    color = "#6b7280"          # Gray

# -----------------------
# Metric Cards
# -----------------------

c1, c2,= st.columns(2)

with c1:
    st.markdown(f"""
    <div class="metric-card">
    <div class="metric-title">PM2.5</div>
    <div class="metric-value">{pm25}</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="metric-card">
    <div class="metric-title">PM10</div>
    <div class="metric-value">{pm10}</div>
    </div>
    """, unsafe_allow_html=True)


st.write("")

c4, c5, = st.columns(2)

with c4:
    st.markdown(f"""
    <div class="metric-card">
    <div class="metric-title">Temperature</div>
    <div class="metric-value">{temperature} °C</div>
    </div>
    """, unsafe_allow_html=True)

with c5:
    st.markdown(f"""
    <div class="metric-card">
    <div class="metric-title">Humidity</div>
    <div class="metric-value">{humidity}%</div>
    </div>
    """, unsafe_allow_html=True)


st.divider()

# -----------------------
# AQI Indicator
# -----------------------

st.subheader("Air Quality Status")

st.markdown(
    f"""
<div style="padding:20px;
background:{color};
border-radius:12px;
color:white;
font-size:26px;
font-weight:bold;
text-align:center;">

{status}

</div>
""",
    unsafe_allow_html=True,
)

st.divider()


# -----------------------
# Progress Bars
# -----------------------

st.subheader("Current Levels")

st.write("PM2.5")
st.progress(min(pm25 / 150, 1.0))

st.write("PM10")
st.progress(min(pm10 / 180, 1.0))

st.write("Temperature")
st.progress(min(temperature / 50, 1.0))

st.write("Humidity")
st.progress(min(humidity / 100, 1.0))


st.divider()

# -----------------------
# Latest Reading
# -----------------------

st.subheader("Latest MQTT Packet")

df = pd.DataFrame([data])

st.dataframe(df, use_container_width=True)

st.caption(
    "Last Updated : " + datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)

st.success(" Dashboard Running Successfully")

# -----------------------
# Auto Refresh
# -----------------------

st.markdown(
"""
<script>
setTimeout(function(){
    window.location.reload();
},2000);
</script>
""",
unsafe_allow_html=True
)