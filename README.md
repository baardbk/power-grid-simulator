\# Power Grid Distribution Simulator



Simulation of a Norwegian 22 kV radial distribution network with automated 

protection relay logic, IEC 61850 communication, and SCADA visualization.



Built as a portfolio project to demonstrate practical competence in power 

systems engineering, industrial communication protocols, and energy data 

infrastructure.



\## What it does



\- Models a 132/22 kV substation with four outgoing feeders and a wind farm

\- Runs 24-hour load flow simulations with time-varying load and wind profiles

\- Implements IEC 60255 inverse-time overcurrent protection with automatic 

&#x20; fault isolation

\- Publishes protection events as IEC 61850 GOOSE messages over MQTT

\- Stores simulation results in InfluxDB 3 Core time-series database

\- Visualizes voltage profiles and power flow in a Grafana SCADA dashboard



\## Architecture



pandapower (load flow)

↓

Protection logic (IEC 60255)

↓

MQTT broker (Mosquitto) ← IEC 61850 GOOSE messages

↓

InfluxDB 3 Core (time-series storage)

↓

Grafana (SCADA dashboard)



\## Tech stack



| Component | Tool |

|---|---|

| Network modeling | pandapower |

| Protection logic | Python (IEC 60255) |

| Communication | paho-mqtt, IEC 61850 |

| Time-series database | InfluxDB 3 Core |

| Visualization | Grafana |

| Language | Python 3.13 |



\## Project structure



power-grid-simulator/

├── network/          # Pandapower network model and time simulation

├── protection/       # Overcurrent protection and fault isolation logic

├── iec61850/         # MQTT publisher and subscriber (IEC 61850 GOOSE)

├── scada/            # InfluxDB writer and Grafana dashboard export

├── data/             # Load and wind generation profiles

└── docs/             # Documentation



\## Requirements



\- Python 3.13 (Anaconda)

\- Mosquitto MQTT broker

\- InfluxDB 3 Core

\- Grafana



Install Python dependencies:

pip install pandapower paho-mqtt influxdb3-python pyiec61850



\## Running the simulation



1\. Start InfluxDB 3 Core

2\. Start Mosquitto broker

3\. Run the 24-hour simulation and write to InfluxDB:

python scada/influx\_writer.py



4\. To simulate a fault and observe protection response:

python protection/fault\_isolation.py



5\. Open Grafana at http://localhost:3000 and import 

&#x20;  `scada/grafana\_dashboard.json`



\## Key results



\- Voltage violations identified at Understasjon 3 during peak load hours 

&#x20; (07:00-08:00 and 17:00-18:00) when wind generation is low

\- Automatic fault isolation demonstrated: L2 trips in 1.85 seconds for a 

&#x20; fault at Understasjon 2, restoring normal voltage profile on healthy feeders

\- Full IEC 61850 GOOSE event chain verified: fault detection → protection 

&#x20; trip → MQTT publish → subscriber receive



\## Standards referenced



\- IEC 60255 — Measuring relays and protection equipment

\- IEC 61850 — Communication networks and systems in substations

