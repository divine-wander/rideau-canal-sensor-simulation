# Rideau Canal Skateway – IoT Sensor Simulation
**Author:** Morgan Wahome Githae
## 1. Project Overview

This component simulates three IoT monitoring devices along the Rideau Canal Skateway in Ottawa, Ontario. The simulator generates environmental measurements every 10 seconds and transmits them to Azure IoT Hub for real-time processing.

The simulated data represents different ice and weather conditions, allowing the monitoring system to evaluate skating safety and demonstrate an end-to-end cloud-based IoT architecture.

## 2. Monitoring Locations

| Location | Device ID | Expected Safety Status |
|---|---|---|
| Dow's Lake | `dows-lake-sensor` | Safe |
| Fifth Avenue | `fifth-avenue-sensor` | Caution |
| National Arts Centre (NAC) | `nac-sensor` | Unsafe |

Each device generates measurements within predefined environmental ranges to demonstrate different safety classifications.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14.5 | Sensor simulation and telemetry generation |
| Azure IoT Hub | IoT device registration and telemetry ingestion |
| Azure IoT Device SDK | Device authentication and message transmission |
| python-dotenv | Loading environment variables |
| JSON | Structured telemetry format |
| Git and GitHub | Version control and source code management |

## 4. Prerequisites

- Python 3.14 or a compatible Python version.
- Azure subscription.
- Azure IoT Hub with three registered devices.
- Individual device connection strings.
- Git.
- Active internet connection.

## 5. Installation

Clone the repository:

```bash
git clone https://github.com/divine-wander/rideau-canal-sensor-simulation.git
cd rideau-canal-sensor-simulation
```

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```powershell
pip install -r requirements.txt
```

## 6. Configuration

Create a local `.env` file using the provided configuration template:

```powershell
Copy-Item .env.example .env
```

Update the following environment variables with the connection strings obtained from the corresponding Azure IoT Hub devices.

```env
DOWS_LAKE_CONNECTION_STRING=your_device_connection_string
FIFTH_AVENUE_CONNECTION_STRING=your_device_connection_string
NAC_CONNECTION_STRING=your_device_connection_string
```

| Environment Variable | Description |
|---|---|
| `DOWS_LAKE_CONNECTION_STRING` | Authentication credentials for Dow's Lake sensor |
| `FIFTH_AVENUE_CONNECTION_STRING` | Authentication credentials for Fifth Avenue sensor |
| `NAC_CONNECTION_STRING` | Authentication credentials for NAC sensor |

The `.env` file is excluded from version control to protect device credentials.

## 7. Running the Simulator

Start the sensor simulator:

```powershell
python sensor_simulator.py
```

The simulator establishes connections to Azure IoT Hub and continuously transmits environmental measurements from all three monitoring locations every 10 seconds.

Press `Ctrl+C` to stop the simulation and close the device connections gracefully.

### Expected Telemetry Throughput

| Metric | Expected Value |
|---|---:|
| Transmission interval | 10 seconds |
| Messages per device per minute | 6 |
| Total messages per minute | 18 |
| Messages per location per five-minute window | 30 |
| Total messages per five-minute window | 90 |
| Total messages per hour | 1,080 |

## 8. Code Structure

```text
rideau-canal-sensor-simulation/
├── sensor_simulator.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### Implemented Functions

| Function | Responsibility |
|---|---|
| `generate_reading(sensor)` | Generates environmental measurements and constructs a timestamped telemetry record for the specified sensor. |
| `main()` | Initializes IoT device clients, manages connections, continuously transmits telemetry and handles graceful shutdown. |

The simulator uses predefined measurement ranges and randomized values to generate varying environmental conditions for each monitoring location.

## 9. Telemetry Data Schema

Each sensor reading is transmitted as a JSON message.

| Field | Data Type | Description |
|---|---|---|
| `deviceId` | String | Unique IoT device identifier |
| `location` | String | Monitoring location |
| `timestamp` | String | UTC timestamp in ISO 8601 format |
| `iceThickness` | Number | Ice thickness in centimetres |
| `surfaceTemperature` | Number | Ice surface temperature in degrees Celsius |
| `snowAccumulation` | Number | Snow accumulation in centimetres |
| `externalTemperature` | Number | External air temperature in degrees Celsius |

### Example Telemetry Message

```json
{
  "deviceId": "dows-lake-sensor",
  "location": "Dow's Lake",
  "timestamp": "2026-12-12T15:25:00Z",
  "iceThickness": 35.42,
  "surfaceTemperature": -5.63,
  "snowAccumulation": 4.82,
  "externalTemperature": -8.15
}
```

The values above are illustrative examples of generated sensor telemetry.

## 10. Simulated Environmental Conditions

| Location | Ice Thickness (cm) | Surface Temperature (°C) | Expected Status |
|---|---:|---:|---|
| Dow's Lake | 32–38 | -8 to -3 | Safe |
| Fifth Avenue | 26–29 | -1.8 to -0.2 | Caution |
| NAC | 20–24 | 0.5 to 3 | Unsafe |

Snow accumulation and external temperature also vary during the simulation.

The simulator does not determine the final safety classification. Azure Stream Analytics applies the safety rules to aggregated measurements using five-minute tumbling windows.

## 11. Data Flow

```mermaid
flowchart LR
    A["Python Sensor Simulator"] --> B["Azure IoT Hub"]
    B --> C["Azure Stream Analytics"]
    C --> D["Azure Cosmos DB"]
    C --> E["Azure Blob Storage"]
    D --> F["Monitoring Dashboard"]
```

Azure IoT Hub receives telemetry from all three devices. Stream Analytics processes the incoming measurements and distributes aggregated results to Cosmos DB and Blob Storage.

The dashboard retrieves the processed records from Cosmos DB for visualization.

## 12. Testing and Validation

The sensor simulator was successfully tested with three registered Azure IoT Hub devices.

The following results were verified during implementation:

- All three devices successfully transmitted telemetry.
- Stream Analytics received and processed incoming messages.
- Complete five-minute aggregation windows contained 30 readings per monitoring location.
- Processed records were successfully stored in Cosmos DB and Blob Storage.
- All three monitoring locations were displayed on the local and Azure-hosted dashboards.

These results confirmed successful communication between the sensor simulation and the cloud processing pipeline.

## 13. Troubleshooting

| Issue | Possible Cause | Solution |
|---|---|---|
| Authentication failure | Invalid connection string | Verify the corresponding device credentials. |
| SAS authentication failure | Local authentication is disabled | Verify IoT Hub and device authentication settings. |
| Module not found | Dependencies are missing | Activate the virtual environment and install dependencies. |
| No telemetry received | Network or device connection issue | Check internet connectivity and IoT Hub metrics. |
| Missing environment variables | Incorrect `.env` configuration | Verify variable names against `.env.example`. |
| Messages not processed | Stream Analytics configuration issue | Verify the job status and IoT Hub input configuration. |

## 14. Security Considerations

- Each simulated sensor uses individual device authentication credentials.
- Sensitive connection strings are stored locally in environment variables.
- The `.env` file and virtual environment are excluded from Git.
- The public repository contains only placeholder credentials.
- Device credentials should be rotated if accidentally exposed.

## 15. Related Repositories

- [Main Project Documentation](https://github.com/divine-wander/rideau-canal-monitoring)
- [Monitoring Dashboard](https://github.com/divine-wander/rideau-canal-dashboard)
- [Azure-hosted Dashboard](https://rideau-dashboard-mwg.azurewebsites.net)


## 17. References

- [Azure IoT Hub Documentation](https://learn.microsoft.com/en-us/azure/iot-hub/)
- [Azure IoT Device SDK for Python](https://github.com/Azure/azure-iot-sdk-python)
- [Azure Stream Analytics Documentation](https://learn.microsoft.com/en-us/azure/stream-analytics/)
- [Python Documentation](https://docs.python.org/3/)

---