import json
import time

def simulate_iot_alert():
    print("IoT Device: Capturing classroom input...")
    time.sleep(2)

    alert_data = {
        "device": "Smart Classroom Sensor",
        "event": "Instructor Speaking",
        "status": "Active"
    }

    print("IoT Alert Generated:", json.dumps(alert_data))
    return alert_data