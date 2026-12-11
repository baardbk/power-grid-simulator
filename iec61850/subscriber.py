import paho.mqtt.client as mqtt
import json
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Koblet til MQTT-broker, statuskode: {reason_code}")
    client.subscribe("GRID_SIM/#")

def on_message(client, userdata, message):
    topic = message.topic
    payload = json.loads(message.payload.decode())
    
    print(f"\n--- HENDELSE MOTTATT ---")
    print(f"Topic:     {topic}")
    print(f"Timestamp: {payload['timestamp']}")
    print(f"Linje:     {payload['line']}")
    print(f"Hendelse:  {payload['event']}")
    print(f"Utløsingstid: {payload['trip_time_s']} s")
    print(f"Strøm:     {payload['I_measured_ka']} kA")

if __name__ == "__main__":
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect("localhost", 1883)
    print("Lytter etter vernhendelser (GOOSE-inspirerte meldinger over MQTT)...")
    client.loop_forever()