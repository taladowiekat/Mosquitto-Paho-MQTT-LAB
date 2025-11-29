# Mosquitto + Paho MQTT LAB

**Student Name:** Tala Dowiekat  
**Course:** IOT  
**Lab Title:** MQTT with Mosquitto + Python Paho  

---

### 🔥 Objective
Implement IoT MQTT communication using:
- Mosquitto Broker
- Paho MQTT Python Client
- Multiple Publishers & Subscribers

---

### 📡 Topics Implemented

| Sensor Type | Publish Topic |
|------------|---------------|
| Temperature | `sensor/temp` |
| Humidity    | `sensor/humidity` |
| People Count | `sensor/people` |

---

### 📁 Files Included

| File Type | Filename |
|----------|----------|
| Publisher Scripts | `publisher_temp.py`, `publisher_humidity.py`, `publisher_people.py` |
| Subscriber Scripts | `subscriber_temp.py`, `subscriber_humidity.py`, `subscriber_people.py` |
| Screenshots Folder | `screenshots/` |
| Documentation File | `README.md` |

---

### 🚀 How to Run

#### 1️⃣ Start Broker
```bash
sudo systemctl start mosquitto

#### 2️⃣ Run Subscribers (3 terminals)
python3 subscriber_temp.py
python3 subscriber_humidity.py
python3 subscriber_people.py

#### 3️⃣ Run Publishers (3 terminals)
python3 publisher_temp.py
python3 publisher_humidity.py
python3 publisher_people.py

📷 Required Screenshots Included

✔ Temperature PUB/SUB
✔ Humidity PUB/SUB
✔ People Counter PUB/SUB

All screenshots saved in /screenshots folder.

🔚 Result

Real-time MQTT streaming successfully achieved 🎉
Subscribers continuously receive updates from all publishers as shown:

PUB TEMP     → ID | Temperature=31°C
SUB TEMP     → ID | Temperature=31°C

PUB HUMIDITY → ID | Humidity=74%
SUB HUMIDITY → ID | Humidity=74%

PUB PEOPLE   → ID | People_Count=18
SUB PEOPLE   → ID | People_Count=18

