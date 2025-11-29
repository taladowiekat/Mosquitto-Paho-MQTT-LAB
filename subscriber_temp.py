import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    print("SUB TEMP →", msg.payload.decode())

client = mqtt.Client("sub_temp")
client.on_message = on_message
client.connect("localhost",1883)
client.subscribe("sensor/temp")
client.loop_forever()
