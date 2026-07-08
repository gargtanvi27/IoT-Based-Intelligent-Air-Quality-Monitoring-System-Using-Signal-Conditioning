import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Graphs",
    layout="wide"
)

st.title(" Sensor Trend Analysis")

filename = "sensor_history.csv"

if not os.path.exists(filename):

    st.warning("No historical data found.")
    st.stop()

df = pd.read_csv(filename)

# Keep latest 50 readings
df = df.tail(50)

st.subheader("Recent Sensor Data")

st.dataframe(df, use_container_width=True)

st.divider()

col1, col2 = st.columns(2)

with col1:

    st.subheader("PM2.5 Trend")

    st.line_chart(df.set_index("time")["pm25"])

with col2:

    st.subheader("PM10 Trend")

    st.line_chart(df.set_index("time")["pm10"])

st.divider()

col4, col5 = st.columns(2)


with col4:

    st.subheader("Temperature Trend")

    st.line_chart(df.set_index("time")["temperature"])

st.divider()


with col5:

    st.subheader("Humidity Trend")

    st.line_chart(df.set_index("time")["humidity"])

    
col7 = st.container() 

with col7:

    st.subheader("Air Quality Trend")

    st.line_chart(df.set_index("time")["quality"])

#This is just a comment.