#!/usr/bin/python3

import json
import random
import time
import os

temperature = 24.0
distance = 50.0
battery = 100.0

# The default is the path used on the target; SENSOR_OUTPUT lets the
# simulator run on a development machine (see tools/preview_dashboard.py).
output_file = os.environ.get("SENSOR_OUTPUT", "/var/www/sensors.json")

print("Starting simulated sensor system...")

while True:
    temperature += random.uniform(-0.5, 0.5)
    distance += random.uniform(-2.0, 2.0)
    battery -= random.uniform(0.0, 0.03)

    temperature = max(15.0, min(40.0, temperature))
    distance = max(5.0, min(150.0, distance))
    battery = max(0.0, battery)

    data = {
        "temperature_c": round(temperature, 2),
        "distance_cm": round(distance, 2),
        "battery_percent": round(battery, 2),
        "timestamp": time.time(),
        "simulation": True
    }

    temporary_file = output_file + ".tmp"

    with open(temporary_file, "w") as file:
        json.dump(data, file)

    os.replace(temporary_file, output_file)

    print(data, flush=True)

    time.sleep(1)
