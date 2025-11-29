import paho.mqtt.client as mqtt, time, random

client = mqtt.Client("temp_pub")
client.connect("localhost",1883)

while True:
    temp = random.randint(20,35)
    msg = f"YourStudentID | Temperature={temp}"
    client.publish("sensor/temp",msg)
    print("PUB TEMP →",msg)
    time.sleep(1)

