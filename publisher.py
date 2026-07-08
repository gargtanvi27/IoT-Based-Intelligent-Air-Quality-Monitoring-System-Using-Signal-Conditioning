import json
import random
import time
import paho.mqtt.client as mqtt

# ==========================================================
# MQTT Configuration
# ==========================================================

BROKER = "broker.hivemq.com"
PORT = 1883
TOPIC = "tanvi/airquality"

# ==========================================================
# MQTT Client
# ==========================================================

client = mqtt.Client()

# ==========================================================
# Connect Callback
# ==========================================================

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connected to MQTT Broker")
    else:
        print(f"❌ Connection Failed. Error Code: {rc}")

client.on_connect = on_connect

print("Connecting to MQTT Broker...")

client.connect(BROKER, PORT, 60)

client.loop_start()

print("Publishing sensor data every 2 seconds...\n")

# ==========================================================
# Publish Sensor Data
# ==========================================================

try:

    while True:

        sensor_data = {

            "pm25": random.randint(20, 150),

            "pm10": random.randint(30, 180),

            "co2": random.randint(400, 1500),

            "temperature": round(random.uniform(20, 40), 1),

            "humidity": round(random.uniform(30, 80), 1),

            "voc": random.randint(100, 800)

        }

        message = json.dumps(sensor_data)

        result = client.publish(TOPIC, message)

        if result.rc == mqtt.MQTT_ERR_SUCCESS:

            print("==============================")
            print("📤 Sensor Data Published")
            print("==============================")

            for key, value in sensor_data.items():
                print(f"{key:15}: {value}")

            print()

        else:

            print("❌ Failed to publish message")

        time.sleep(2)

except KeyboardInterrupt:

    print("\nStopping Publisher...")

finally:

    client.loop_stop()

    client.disconnect()

    print("Disconnected from MQTT Broker")