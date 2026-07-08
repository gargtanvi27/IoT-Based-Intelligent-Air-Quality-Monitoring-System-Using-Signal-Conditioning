import json
import os
import time
from plyer import notification

JSON_FILE = "latest_data.json"
STATE_FILE = "notification_state.json"

# -------------------------------
# Create state file if it doesn't exist
# -------------------------------
if not os.path.exists(STATE_FILE):
    state = {
        "quality": "UNKNOWN",
        "pm25": "NORMAL",
        "pm10": "NORMAL",
        "temperature": "NORMAL",
        "humidity": "NORMAL"
    }

    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

print("===================================")
print(" Air Quality Notification Service")
print("===================================")
print("Waiting for sensor updates...\n")

while True:

    try:

        if os.path.exists(JSON_FILE):

            with open(JSON_FILE, "r") as f:
                data = json.load(f)

            pm25 = data["pm25"]
            pm10 = data["pm10"]
            temperature = data["temperature"]
            humidity = data["humidity"]
            quality = data["quality"]

            with open(STATE_FILE, "r") as f:
                state = json.load(f)

            # -----------------------------------
            # Determine Current States
            # -----------------------------------

            # PM2.5
            if pm25 > 55:
                pm25_state = "CRITICAL"
            elif pm25 > 35:
                pm25_state = "HIGH"
            else:
                pm25_state = "NORMAL"

            # PM10
            if pm10 > 150:
                pm10_state = "CRITICAL"
            elif pm10 > 100:
                pm10_state = "HIGH"
            else:
                pm10_state = "NORMAL"

            # Temperature
            if temperature > 35:
                temp_state = "HIGH"
            elif temperature < 15:
                temp_state = "LOW"
            else:
                temp_state = "NORMAL"

            # Humidity
            if humidity > 70:
                humidity_state = "HIGH"
            elif humidity < 30:
                humidity_state = "LOW"
            else:
                humidity_state = "NORMAL"

            # -----------------------------------
            # Air Quality Notification
            # -----------------------------------

            if quality != state["quality"]:

                if quality == "GOOD":

                    notification.notify(
                        title="Air Quality Improved",
                        message="Air quality is now GOOD. Environment is safe.",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                elif quality == "MODERATELY BAD":

                    notification.notify(
                        title="Air Quality Warning",
                        message="Air quality is MODERATELY BAD. Consider wearing a mask.",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                elif quality == "BAD":

                    notification.notify(
                        title="Critical Air Quality Alert",
                        message="Air quality is BAD. Stay indoors immediately.",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                state["quality"] = quality

            # -----------------------------------
            # PM2.5 Notification
            # -----------------------------------

            if pm25_state != state["pm25"]:

                if pm25_state == "HIGH":

                    notification.notify(
                        title="High PM2.5",
                        message=f"PM2.5 = {pm25:.1f} µg/m³",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                elif pm25_state == "CRITICAL":

                    notification.notify(
                        title="Critical PM2.5",
                        message=f"PM2.5 = {pm25:.1f} µg/m³",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                elif pm25_state == "NORMAL":

                    notification.notify(
                        title="PM2.5 Normal",
                        message="PM2.5 has returned to a safe level.",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                state["pm25"] = pm25_state

            # -----------------------------------
            # PM10 Notification
            # -----------------------------------

            if pm10_state != state["pm10"]:

                if pm10_state == "HIGH":

                    notification.notify(
                        title="High PM10",
                        message=f"PM10 = {pm10:.1f} µg/m³",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                elif pm10_state == "CRITICAL":

                    notification.notify(
                        title="Critical PM10",
                        message=f"PM10 = {pm10:.1f} µg/m³",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                elif pm10_state == "NORMAL":

                    notification.notify(
                        title="PM10 Normal",
                        message="PM10 has returned to a safe level.",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                state["pm10"] = pm10_state

            # -----------------------------------
            # Temperature Notification
            # -----------------------------------

            if temp_state != state["temperature"]:

                if temp_state == "HIGH":

                    notification.notify(
                        title="High Temperature",
                        message=f"Temperature = {temperature:.1f} °C",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                elif temp_state == "LOW":

                    notification.notify(
                        title="Low Temperature",
                        message=f"Temperature = {temperature:.1f} °C",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                elif temp_state == "NORMAL":

                    notification.notify(
                        title="Temperature Normal",
                        message="Temperature has returned to the normal range.",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                state["temperature"] = temp_state

            # -----------------------------------
            # Humidity Notification
            # -----------------------------------

            if humidity_state != state["humidity"]:

                if humidity_state == "HIGH":

                    notification.notify(
                        title="High Humidity",
                        message=f"Humidity = {humidity:.1f}%",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                elif humidity_state == "LOW":

                    notification.notify(
                        title="Low Humidity",
                        message=f"Humidity = {humidity:.1f}%",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                elif humidity_state == "NORMAL":

                    notification.notify(
                        title="Humidity Normal",
                        message="Humidity has returned to the normal range.",
                        app_name="Air Quality Monitor",
                        timeout=10
                    )

                state["humidity"] = humidity_state

            # -----------------------------------
            # Save Current States
            # -----------------------------------

            with open(STATE_FILE, "w") as f:
                json.dump(state, f)

        time.sleep(2)

    except Exception as e:

        print("Error:", e)
        time.sleep(2)