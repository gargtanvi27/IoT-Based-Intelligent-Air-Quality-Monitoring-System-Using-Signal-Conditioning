import subprocess
import sys
import time
from streamlit_autorefresh import st_autorefresh

st_autorefresh(interval=2000, key="refresh")

# Start MQTT subscriber
subscriber = subprocess.Popen([sys.executable, "subscriber.py"])

# Start notification service
notification = subprocess.Popen([sys.executable, "notification.py"])

# Wait a moment for them to start
time.sleep(2)

try:
    # Launch Streamlit
    subprocess.run([
        sys.executable,
        "-m",
        "streamlit",
        "run",
        "app.py"
    ])
finally:
    subscriber.terminate()
    notification.terminate()