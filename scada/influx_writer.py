from influxdb_client_3 import InfluxDBClient3, Point
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from network.time_simulation import run_time_simulation



def create_influx_client():
    # Token leses fra miljøvariabel, slik at den aldri ligger i koden
    token = os.environ.get("INFLUX_TOKEN")
    if not token:
        raise RuntimeError("Sett miljøvariabelen INFLUX_TOKEN før du kjører skriptet.")
    client = InfluxDBClient3(
        token=token,
        host=os.environ.get("INFLUX_HOST", "http://localhost:8181"),
        database=os.environ.get("INFLUX_DATABASE", "power_grid")
    )
    return client

def write_grid_state(client, hour, v_us1, v_us3, slack_mw, load_scale, wind_scale):
    point = Point("grid_state") \
        .tag("node_id", "host01") \
        .field("v_us1_pu", float(v_us1)) \
        .field("v_us3_pu", float(v_us3)) \
        .field("slack_mw", float(slack_mw)) \
        .field("load_scale", float(load_scale)) \
        .field("wind_scale", float(wind_scale)) \
        .field("hour", int(hour))
    
    client.write(record=point)
    print(f"Skrev time {hour}: V_US3={v_us3:.4f} pu, Slack={slack_mw:.2f} MW")

if __name__ == "__main__":
    results = run_time_simulation()
    client = create_influx_client()

    for r in results:
        write_grid_state(
            client,             
            hour=r["hour"],
            v_us1=r["v_us1_pu"],
            v_us3=r["v_us3_pu"],
            slack_mw=r["slack_mw"],
            load_scale=r["load_scale"],
            wind_scale=r["wind_scale"]
            )
    client.close()
