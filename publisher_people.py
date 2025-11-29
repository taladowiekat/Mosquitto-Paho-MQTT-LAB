import paho.mqtt.client as mqtt, time, random

client = mqtt.Client("people_pub")
client.connect("localhost",1883)

while True:
    ppl = random.randint(1,25)
    msg = f"12112286 | People_Count={ppl}"
    client.publish("sensor/people",msg)
    print("PUB PEOPLE →",msg)
    time.sleep(1)

