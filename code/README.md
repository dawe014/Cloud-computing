# IoT Edge, Fog, and Cloud Integration (Local & Real Cloud)

---

## 🏫 Academic Information

- **University:** Jimma University
- **Institute:** Jimma Institute of Technology
- **Department:** Software Engineering
- **Course:** Fundamentals of Cloud Computing and IoT
- **Group:** 9

---

## 🎯 Project Objective

The objective of this project is to demonstrate **IoT Edge, Fog, and Cloud integration** using two approaches:

1. **Local Simulation Approach** – Cloud behavior is simulated locally.
2. **Real Cloud Approach** – Data is sent to a real IoT cloud platform (ThingSpeak).

Both approaches demonstrate **edge processing, reduced latency, and selective cloud communication**.

---

## 🧠 System Overview

In both implementations:

- Sensor data is generated locally.
- Edge processing is performed using threshold-based logic.
- Only abnormal data is transmitted to cloud storage.

This design reflects real-world IoT systems.

---

## 🛠 Tools and Technologies

- **Programming Language:** Python
- **Edge Device:** Local PC / Laptop
- **Cloud Platforms:**

  - Local file-based cloud (simulation)
  - ThingSpeak IoT Cloud (Free)

- **Libraries Used:**

  - `random`
  - `time`
  - `requests` (for real cloud)

---

## 📁 Project Folder Structure

```
Group-9-IoT-Edge-Fog-Cloud/
│
├── code/
│   ├── edge_processing_local.py
│   └── edge_to_cloud_thingspeak.py
│
├── screenshots/
│   ├── local_edge_output.png
│   ├── local_cloud_storage.png
│   ├── thingspeak_terminal.png
│   └── thingspeak_dashboard.png
│
├── diagrams/
│   ├── architecture_diagram.png
│   └── data_flow_diagram.png
│
└── README.md
```

---

# 🔹 PART A: LOCAL EDGE + SIMULATED CLOUD

## 📌 Description

This implementation simulates an IoT system where the **cloud is represented by a local storage file**. It demonstrates the edge-to-cloud concept without requiring internet access.

---

## ⚙️ How It Works

- Temperature data is generated randomly.
- Edge device checks a threshold (35°C).
- If temperature is high, data is written to a file representing cloud storage.
- Normal data is processed locally only.

---

## ▶️ Running the Local Version

```bash
python edge_processing_local.py
```

---

## 📄 Local Cloud Storage

- File: `cloud_storage.txt`
- Stores timestamped abnormal readings only.

---

## 📸 Local Screenshots

- Edge processing output
- Cloud storage file content

---

# 🔹 PART B: EDGE + REAL CLOUD (THINGSPEAK)

## 📌 Description

This implementation uses **ThingSpeak**, a free IoT cloud platform, to store and visualize real sensor data.

---

## ⚙️ Setup Instructions

### 1️⃣ Install Required Library

```bash
pip install requests
```

---

### 2️⃣ Create ThingSpeak Channel

1. Sign up at [https://thingspeak.com](https://thingspeak.com)
2. Create a new channel
3. Enable **Field 1 – Temperature**
4. Copy the **Write API Key**

---

### 3️⃣ Configure the Code

Open:

```
edge_to_cloud_thingspeak.py
```

Replace:

```python
API_KEY = "PUT_YOUR_WRITE_API_KEY_HERE"
```

with your ThingSpeak **Write API Key**.

---

## ▶️ Running the Real Cloud Version

```bash
python edge_to_cloud_thingspeak.py
```

---

## ☁️ Cloud Output

- Data is sent to ThingSpeak only when temperature exceeds threshold.
- Cloud dashboard displays real-time temperature graph.

---

## 📸 Cloud Screenshots

- Terminal showing successful cloud upload
- ThingSpeak dashboard visualization

---

## 🔐 Security Considerations

- API keys are kept confidential.
- Only filtered data is sent to the cloud.
- Local processing protects sensitive data.

---

## ✅ Conclusion

This project demonstrates both **simulated and real IoT cloud integration**. The local version explains core concepts, while the real cloud version validates practical deployment using a free IoT cloud service.

---

## 📚 References

- ThingSpeak Documentation
- AWS IoT Concepts
- Microsoft Azure IoT Edge
- Course Lecture Notes

---

## 🎓 Academic Note

Both implementations are included to satisfy **theoretical understanding** and **practical validation** requirements for the course.
