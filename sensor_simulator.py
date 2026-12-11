#OpenAI was used to generate the code
#Rideau Canal Sensor Simulation
import os
import json
import random
import time

from datetime import datetime, timezone
from azure.iot.device import IoTHubDeviceClient, Message
from dotenv import load_dotenv

load_dotenv()

SEND_INTERVAL = 10

# Configure the three monitoring locations
SENSORS = [
    {
        "device_id": "dows-lake-sensor",
        "location": "Dow's Lake",
        "connection_env": "DOWS_LAKE_CONNECTION_STRING",
        "ice_range": (32, 38),
        "surface_range": (-8, -3),
    },
    {
        "device_id": "fifth-avenue-sensor",
        "location": "Fifth Avenue",
        "connection_env": "FIFTH_AVENUE_CONNECTION_STRING",
        "ice_range": (26, 29),
        "surface_range": (-1.8, -0.2),
    },
    {
        "device_id": "nac-sensor",
        "location": "NAC",
        "connection_env": "NAC_CONNECTION_STRING",
        "ice_range": (20, 24),
        "surface_range": (0.5, 3),
    },
]


# Generate simulated environmental readings
def generate_reading(sensor):
    return {
        "deviceId": sensor["device_id"],
        "location": sensor["location"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "iceThickness": round(random.uniform(*sensor["ice_range"]), 2),
        "surfaceTemperature": round(random.uniform(*sensor["surface_range"]), 2),
        "snowAccumulation": round(random.uniform(0, 10), 2),
        "externalTemperature": round(random.uniform(-15, 2), 2),
    }


def main():
    clients = []

    try:
        # Authenticate and connect each sensor
        for sensor in SENSORS:
            connection_string = os.getenv(sensor["connection_env"])

            if not connection_string:
                raise ValueError(
                    f"Missing configuration: {sensor['connection_env']}"
                )

            client = IoTHubDeviceClient.create_from_connection_string(
                connection_string
            )

            clients.append((sensor, client))
            client.connect()

            print(f"Connected: {sensor['location']}")

        print("\nRideau Canal sensor simulation started.\n")

        # Send readings every 10 seconds
        while True:
            cycle_start = time.monotonic()

            for sensor, client in clients:
                reading = generate_reading(sensor)

                message = Message(json.dumps(reading))
                message.content_encoding = "utf-8"
                message.content_type = "application/json"

                client.send_message(message)

                print(f"Sent: {json.dumps(reading)}")

            print("-" * 70)

            elapsed = time.monotonic() - cycle_start
            time.sleep(max(0, SEND_INTERVAL - elapsed))

    except KeyboardInterrupt:
        print("\nStopping sensor simulation...")

    finally:
        # Close all device connections
        for sensor, client in clients:
            client.shutdown()
            print(f"Disconnected: {sensor['location']}")


if __name__ == "__main__":
    main()