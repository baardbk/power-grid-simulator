import paho.mqtt.client as mqtt
import json
import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def create_mqtt_client():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect("localhost", 1883)
    return client

def publish_goose_event(client, line_name, trip_time, I_measured):
    topic = f"GRID_SIM/PROT/PTOC1/{line_name}/Op"
    
    payload = {
        "timestamp": datetime.datetime.now().isoformat(),
        "line": line_name,
        "event": "TRIP",
        "trip_time_s": round(float(trip_time), 3),
        "I_measured_ka": round(float(I_measured), 4),
        "quality": "good"
    }
    
    client.publish(topic, json.dumps(payload))
    print(f"GOOSE publisert: {topic}")
    print(f"Payload: {json.dumps(payload, indent=2)}")


if __name__ == "__main__":
    client = create_mqtt_client()
    publish_goose_event(client, "L2", trip_time = 1.854, I_measured=1.226)
    client.disconnect()
