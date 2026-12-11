import json
import random
import time
from datetime import datetime, timezone

time_interval = 5

locations = {
    "dows-lake": {
        "location": "Dow's Lake",
        "ice_thickness_cm": 32.0,
        "surface_temperature_c": -4.0,
        "snow_accumulation_cm": 8.0,
        "external_temperature_c": -6.0,
    },
    "fifth-avenue": {
        "location": "Fifth Avenue",
        "ice_thickness_cm": 28.0,
        "surface_temperature_c": -1.5,
        "snow_accumulation_cm": 6.0,
        "external_temperature_c": -5.0,
    },
    "nac": {
        "location": "NAC",
        "ice_thickness_cm": 25.0,
        "surface_temperature_c": -0.5,
        "snow_accumulation_cm": 10.0,
        "external_temperature_c": -4.0,
    },
}

def generate_reading(location):
    ice_thickness = max(0.0, location["ice_thickness_cm"] + random.uniform(-0.5, 0.5))
    surface_temperature = location["surface_temperature_c"] + random.uniform(-0.3, 0.3)
    snow_accumulation = max(0.0, location["snow_accumulation_cm"] + random.uniform(-0.2, 0.2))
    external_temperature = location["external_temperature_c"] + random.uniform(-0.5, 0.5)

    return {
        "timestamp": datetime.now().isoformat(),
        "location": location["location"],
        "ice_thickness_cm": round(ice_thickness, 1),
        "surface_temperature_c": round(surface_temperature, 1),
        "snow_accumulation_cm": round(snow_accumulation, 1),
        "external_temperature_c": round(external_temperature, 1),
    }

def main():
    while True:
        for location in locations.values():
            reading = generate_reading(location)
            print(json.dumps(reading))
        time.sleep(time_interval)

main()