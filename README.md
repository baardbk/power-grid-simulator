# Power Grid Distribution Simulator

Simulation of a Norwegian 22 kV distribution network with:
- Load flow analysis (pandapower)
- Protection relay logic (overcurrent, distance)
- IEC 61850 communication (GOOSE/MMS)
- SCADA visualization (Grafana + InfluxDB)

## Status
Work in progress
- Grid model finished
- load profiles mapped
- first time simulation ran


## Planned Tech Stack
- Python 3.13
- pandapower
- libiec61850
- InfluxDB + Grafana
- MQTT
