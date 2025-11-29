import paho.mqtt.client as mqtt, time, random

client = mqtt.Client("humidity_pub")
client.connect("localhost",1883)

while True:
    hum = random.randint(30,90)
    msg = f"12112286 | Humidity={hum}"
    client.publish("sensor/humidity",msg)
    print("PUB HUMIDITY →",msg)
    time.sleep(1)

