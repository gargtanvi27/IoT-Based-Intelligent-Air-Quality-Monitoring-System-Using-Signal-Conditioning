import streamlit as st

st.set_page_config(
    page_title="About",
    layout="wide"
)

st.title(" About the Project")

st.markdown("---")

st.header(" Intelligent Air Quality Monitoring System")

st.write("""
The **Intelligent Air Quality Monitoring System** is an IoT-based solution
designed to monitor environmental conditions in real time.

Sensor data is collected continuously, transmitted using the MQTT protocol,
and displayed through an interactive Streamlit dashboard.

The system helps monitor indoor or outdoor air quality and provides alerts
when pollution levels exceed safe limits.
""")

st.markdown("---")

# -------------------------------------------------

st.header(" Objectives")

st.markdown("""
- Monitor air quality in real time.
- Display live environmental parameters.
- Detect unhealthy air conditions.
- Generate alerts automatically.
- Store historical sensor readings.
- Visualize data using interactive graphs.
- Demonstrate IoT communication using MQTT.
""")

st.markdown("---")

# -------------------------------------------------

st.header(" Technologies Used")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Software")

    st.markdown("""
- Python
- Streamlit
- MQTT
- Paho MQTT
- Pandas
- JSON
- CSV
""")

with col2:

    st.subheader("Hardware")

    st.markdown("""
- ESP32 (or ESP8266)
- MQ135 Gas Sensor
- DHT11 / DHT22
- PM2.5 Dust Sensor
- WiFi Module
""")

st.markdown("---")

# -------------------------------------------------

st.header(" System Architecture")

st.code("""
       1.Sensors
       
       2.ESP32 Device
      
       3. MQTT Broker
          (broker.hivemq.com)
    
       4. Python Subscriber
     
       5. latest_data.json
          sensor_history.csv
    
       6. Streamlit Dashboard
""")

st.markdown("---")

# -------------------------------------------------

st.header(" Dashboard Features")

st.markdown("""
 Live Air Quality Dashboard

 Real-Time MQTT Communication

 AQI Monitoring

 Sensor Health Monitoring

 Historical Data Storage

 Trend Graphs

 Alerts & Notifications

 CSV Download

 Device Status Monitoring
""")

st.markdown("---")

# -------------------------------------------------

st.header(" Project Structure")

st.code("""
AirQualityProject
Project Files
 app.py
 publisher.py
 subscriber.py
 latest_data.json
 sensor_history.csv

Dashboard Pages
 Live Dashboard
 Graphs
 Device Health
 Alerts
 History
 About
""")

st.markdown("---")

# -------------------------------------------------

st.header(" Team Members")

st.info("""
Team Member 1 : Tushar

Team Member 2 : Aditya Jain

Team Member 3 : Hardik

Team Member 4 : Ashmit

Team Member 5 : Tanvi Garg


Guide 1: Anil Arora

Guide 2: Surbhi Sharma
""")

st.markdown("---")

# -------------------------------------------------

st.header(" Future Enhancements")

st.markdown("""
- Email alerts
- SMS notifications
- Mobile application
- Cloud database integration
- Weather API integration
- GPS-based monitoring
- AI-based pollution prediction
- Machine Learning analytics
- Multi-device monitoring
- Google Maps visualization
""")

st.markdown("---")

# -------------------------------------------------

st.header(" Conclusion")

st.success("""
The Intelligent Air Quality Monitoring System demonstrates how IoT, 
MQTT and data visualization can be combined to monitor environmental
conditions in real time. The system enables continuous monitoring, 
historical analysis and timely alerts, making it suitable for smart
homes,  educational institutions,  offices and industrial environments.
""")

st.markdown("---")

st.caption("Developed using Python • Streamlit • MQTT • IoT")
