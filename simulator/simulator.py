import random
import time
import requests

BACKEND_URL = "http://localhost:8080/api/machines/data"

machine_ids = ["M101", "M102", "M103", "M104"]

while True:
    for machine in machine_ids:
        temperature = round(random.uniform(40, 100), 2)
        vibration = round(random.uniform(0.1, 1.0), 2)
        pressure = round(random.uniform(70, 150), 2)
        rpm = random.randint(1000, 3000)

        status = "NORMAL"

        if temperature > 85 or vibration > 0.8:
            status = "WARNING"

        if temperature > 95 or vibration > 0.9:
            status = "CRITICAL"

        payload = {
            "machineId": machine,
            "temperature": temperature,
            "vibration": vibration,
            "pressure": pressure,
            "rpm": rpm,
            "status": status
        }

        try:
            requests.post(BACKEND_URL, json=payload)
            print(f"Sent: {payload}")
        except Exception as e:
            print(e)

    time.sleep(5)