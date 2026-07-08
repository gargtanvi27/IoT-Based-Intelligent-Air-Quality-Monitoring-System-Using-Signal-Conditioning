import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="History",
    layout="wide"
)

st.title("Sensor Data History")

HISTORY_FILE = "sensor_history.csv"

# -----------------------------
# Check if history exists
# -----------------------------
if not os.path.exists(HISTORY_FILE):
    st.warning("No historical data found.")
    st.stop()

# -----------------------------
# Load History
# -----------------------------
df = pd.read_csv(HISTORY_FILE)
# Convert numeric columns
numeric_columns = [
    "pm25",
    "pm10",
    "temperature",
    "humidity"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    

if df.empty:
    st.warning("History file is empty.")
    st.stop()

# -----------------------------
# Create Hour Column
# -----------------------------
df["hour"] = df["time"].astype(str).str[:2] + ":00"

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("History Settings")

view = st.sidebar.radio(
    "History View",
    ["Raw History", "Hourly Summary"]
)

show_all = st.sidebar.checkbox("Show All Records")

if show_all:

    filtered = df

else:

    rows = st.sidebar.slider(
        "Number of Latest Records",
        min_value=10,
        max_value=len(df),
        value=min(100, len(df)),
        step=10
    )

    filtered = df.tail(rows)

# -----------------------------
# Last Packet
# -----------------------------
last_valid = df.dropna(subset=["time"])

if not last_valid.empty:
    last_packet = last_valid.iloc[-1]["time"]
else:
    last_packet = "No Data"
# -----------------------------
# Statistics
# -----------------------------
st.subheader("Statistics")

if view == "Raw History":

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Total Records", len(df))

    with c2:
        st.metric("Last Packet", last_packet)

    with c3:
        st.metric("Broker", "HiveMQ")

    c4, c5, c6, c7 = st.columns(4)

    with c4:
        st.metric(
            "Average PM2.5",
            round(df["pm25"].mean(), 2)
        )

    with c5:
        st.metric(
            "Average PM10",
            round(df["pm10"].mean(), 2)
        )

    with c6:
        st.metric(
            "Average Temperature",
            round(df["temperature"].mean(), 2)
        )

    with c7:
        st.metric(
            "Average Humidity",
            round(df["humidity"].mean(), 2)
        )

    c8, c9 = st.columns(2)

    with c8:
        st.metric(
            "Maximum Temperature",
            round(df["temperature"].max(), 2)
        )

    with c9:
        st.metric(
            "Maximum PM2.5",
            round(df["pm25"].max(), 2)
        )

    st.divider()

    st.subheader("Historical Readings")

    st.dataframe(
        filtered,
        use_container_width=True,
        height=450
    )

else:

    hourly = (
        df.groupby(["date", "hour"])
        .agg(
            Records=("pm25", "count"),

            Avg_Temperature=("temperature", "mean"),
            Max_Temperature=("temperature", "max"),

            Avg_Humidity=("humidity", "mean"),
            Max_Humidity=("humidity", "max"),

            Avg_PM25=("pm25", "mean"),
            Max_PM25=("pm25", "max"),

            Avg_PM10=("pm10", "mean"),
            Max_PM10=("pm10", "max"),

            Quality=("quality", lambda x: x.mode().iloc[0] if not x.mode().empty else "UNKNOWN")
        )
        .reset_index()
    )

    hourly["Date_Time"] = hourly["date"] + " " + hourly["hour"]

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Hourly Packets", len(hourly))

    with c2:
        st.metric(
            "Latest Packet",
            hourly.iloc[-1]["Date_Time"]
        )

    with c3:
        st.metric("Broker", "HiveMQ")

    c4, c5, c6, c7 = st.columns(4)

    with c4:
        st.metric(
            "Average Temperature",
            round(hourly["Avg_Temperature"].mean(), 2)
        )

    with c5:
        st.metric(
            "Maximum Temperature",
            round(hourly["Max_Temperature"].max(), 2)
        )

    with c6:
        st.metric(
            "Average PM2.5",
            round(hourly["Avg_PM25"].mean(), 2)
        )

    with c7:
        st.metric(
            "Average PM10",
            round(hourly["Avg_PM10"].mean(), 2)
        )

    st.divider()

    st.subheader("Hourly Summary")

    if show_all:

        hourly_display = hourly

    else:

        hourly_display = hourly.tail(rows)

    st.dataframe(
        hourly_display,
        use_container_width=True,
        height=450
    )
    st.divider()

# -----------------------------
# Export Data
# -----------------------------
st.subheader("Export Data")

if view == "Raw History":

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Complete History",
        data=csv,
        file_name="sensor_history.csv",
        mime="text/csv"
    )

else:

    csv = hourly.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Hourly Summary",
        data=csv,
        file_name="hourly_summary.csv",
        mime="text/csv"
    )

st.divider()

# -----------------------------
# Hourly Trends
# -----------------------------
if view == "Hourly Summary":

    st.subheader("Hourly Trends")

    col1, col2 = st.columns(2)

    with col1:

        st.write("Average Temperature")

        st.line_chart(
            hourly.set_index("Date_Time")["Avg_Temperature"]
        )

    with col2:

        st.write("Average Humidity")

        st.line_chart(
            hourly.set_index("Date_Time")["Avg_Humidity"]
        )

    col3, col4 = st.columns(2)

    with col3:

        st.write("Average PM2.5")

        st.line_chart(
            hourly.set_index("Date_Time")["Avg_PM25"]
        )

    with col4:

        st.write("Average PM10")

        st.line_chart(
            hourly.set_index("Date_Time")["Avg_PM10"]
        )


# -----------------------------
# Search Records
# -----------------------------
st.subheader("Search Records")

search = st.text_input(
    "Search by Date, Time or Air Quality"
)

if search:

    if view == "Raw History":

        search_df = filtered[
            filtered.astype(str)
            .apply(lambda x: x.str.contains(search, case=False))
            .any(axis=1)
        ]

    else:

        search_df = hourly_display[
            hourly_display.astype(str)
            .apply(lambda x: x.str.contains(search, case=False))
            .any(axis=1)
        ]

    st.dataframe(
        search_df,
        use_container_width=True,
        height=350
    )

st.divider()

# -----------------------------
# History Information
# -----------------------------
st.subheader("History Information")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("History Size (KB)", round(os.path.getsize(HISTORY_FILE)/1024, 2))

with c2:
    st.metric("Total Days Logged", df["date"].nunique())

with c3:
    st.metric("Latest Date", df.iloc[-1]["date"])

st.divider()

# -----------------------------
# Clear History
# -----------------------------
st.subheader("Clear History")

if st.button("Delete All Historical Data"):

    empty = pd.DataFrame(columns=df.columns)

    empty.to_csv(HISTORY_FILE, index=False)

    st.success("History cleared successfully.")

    st.rerun()
    