import json
import os
import pandas as pd
import paho.mqtt.client as mqtt
from datetime import datetime

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "tanvi/airquality"

LATEST_FILE = "latest_data.json"
HISTORY_FILE = "sensor_history.csv"

# ---------- CONNECT ----------
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT Broker")
        client.subscribe(TOPIC)
    else:
        print("Connection failed:", rc)

# ---------- MESSAGE ----------
def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        data["date"] = datetime.now().strftime("%d-%m-%Y")
        data["time"] = datetime.now().strftime("%H:%M:%S")

        print("New data received:", data)

        # write latest JSON
        with open(LATEST_FILE, "w") as f:
            json.dump(data, f, indent=4)

        # append CSV
        df = pd.DataFrame([data])

        if os.path.exists(HISTORY_FILE):
            df.to_csv(HISTORY_FILE, mode="a", header=False, index=False)
        else:
            df.to_csv(HISTORY_FILE, index=False)

    except Exception as e:
        print("Error:", e)

# ---------- IMPORTANT FIX ----------
client = mqtt.Client()   # KEEP SIMPLE (compatible mode)

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)

print("Listening for data...")
client.loop_forever()