import paho.mqtt.client as mqtt
import time
import random
import json

BROKER = "test.mosquitto.org"
PORT = 1883
#USERNAME = "m07p6t1s7@mozmail.com"
#PASSWORD = "Db9aTJ~3'^dGf~8"
TOPIC = "kart/test"

client = mqtt.Client(
    client_id="kart_publisher",
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)


#client.username_pw_set(USERNAME, PASSWORD)

client.connect(BROKER, PORT, 60)
client.loop_start()



telemetry = {
    "batterySOC": 72,
    "MotorTemp": 50,
    "InverterTemp": 55,
    "LapTime": 3,
    "LapTimeDelta": 0.1,
    "FaultLevel": 0,
    "FaultCode": 0,
    "MotorFlag": 0,
    "SystemFlags": [0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0],
    "Odometer": 0,
    "Current": 0,
    "Speed": 10,
    "OperatingTime": 100
}

try:
    n = 10
    while n > 0:
        payload = json.dumps(telemetry)
        client.publish(TOPIC, payload, qos=1)
        print("Sent:", payload)
        time.sleep(1)  # 10 Hz
        n = n - 1
except KeyboardInterrupt:
    pass

client.loop_stop()
client.disconnect()
