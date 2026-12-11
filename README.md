# Power Grid Distribution Simulator

Simulation of a Norwegian 22 kV radial distribution network with inverse-time overcurrent protection, event messaging over MQTT and a Grafana dashboard for monitoring.

## What it does

- Models a 132/22 kV substation (40 MVA transformer) feeding a radial 22 kV network: three line sections to Understasjon 1–3, and a separate line to a 6 MW wind farm
- Runs 24-hour load flow simulations with time-varying load and wind profiles
- Implements IEC 60255 inverse-time overcurrent protection (standard inverse curve) and disconnects the faulted line
- Publishes protection events as GOOSE-inspired JSON messages over MQTT
- Stores voltages and power flow from the 24-hour simulation in InfluxDB 3 Core
- Visualizes voltage profiles and power flow in a Grafana dashboard

## Architecture

```
pandapower (load flow)
        │
        ├──► Protection logic (IEC 60255) ──► MQTT broker (Mosquitto) ──► Subscriber
        │                                     GOOSE-inspired event messages
        │
        └──► InfluxDB 3 Core (24-hour simulation results) ──► Grafana dashboard
```

## Tech stack

| Area | Tool |
|------|------|
| Network modeling | pandapower |
| Protection logic | Python (IEC 60255) |
| Communication | paho-mqtt (Mosquitto broker) |
| Time-series database | InfluxDB 3 Core |
| Visualization | Grafana |
| Language | Python 3.13 |

## Project structure

```
power-grid-simulator/
├── network/      # pandapower network model and 24-hour time simulation
├── protection/   # Overcurrent protection and fault isolation logic
├── iec61850/     # MQTT publisher and subscriber for protection events
├── scada/        # InfluxDB writer and Grafana dashboard export
├── data/         # Load and wind generation profiles
└── docs/         # Architecture notes and dashboard screenshot
```

## Requirements

- Python 3.13
- Mosquitto MQTT broker
- InfluxDB 3 Core
- Grafana

Install Python dependencies:

```
pip install -r requirements.txt
```

## Configuration

The InfluxDB token is read from an environment variable and is never stored in the code:

```
export INFLUX_TOKEN="<your token>"
# optional, defaults shown:
export INFLUX_HOST="http://localhost:8181"
export INFLUX_DATABASE="power_grid"
```

On Windows (PowerShell): `$env:INFLUX_TOKEN="<your token>"`

## Running the simulation

1. Start InfluxDB 3 Core and the Mosquitto broker
2. Run the 24-hour simulation and write the results to InfluxDB:
   ```
   python scada/influx_writer.py
   ```
3. Start the subscriber, then simulate a fault and observe the protection response:
   ```
   python iec61850/subscriber.py
   python protection/fault_isolation.py
   ```
4. Open Grafana at http://localhost:3000 and import `scada/grafana_dashboard.json`

## Key results

- Voltage below the 0.90 pu limit at Understasjon 3 in the peak load hours 07–08 and 17–18 (lowest 0.896 pu)
- Fault at Understasjon 2: the relay on L2 trips after 1.85 s and the line is disconnected. Understasjon 2 and 3 lose supply, and the post-fault load flow confirms a normal voltage profile on the rest of the network
- Event chain from fault detection to protection trip, MQTT publish and subscriber receive works end to end

## Limitations

- Faults are modelled as a large added load (20 MW) in a regular load flow, not as a short circuit. Fault currents and trip times are therefore indicative only. A short-circuit calculation (IEC 60909, `pandapower.shortcircuit`) is not yet implemented.
- All relays use the same time multiplier (TMS = 0.3) and a pickup current of 80 % of the line's thermal rating. The tripping order follows from these settings, not from coordinated time grading between relays.
- Fault isolation disconnects the faulted line. The network is purely radial, so there is no alternative supply or reconfiguration.
- The event messages borrow IEC 61850 naming (PTOC1/Op) but are JSON over MQTT. Real GOOSE is a Layer 2 Ethernet multicast protocol, and this project does not implement IEC 61850.
- The wind farm is modelled as a static generator with no reactive power.

## Standards referenced

- IEC 60255 — Measuring relays and protection equipment
- IEC 61850 — Communication networks and systems in substations (naming only, see Limitations)

## Dashboard

![SCADA Dashboard](docs/dashboard_screenshot.png)
