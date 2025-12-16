import random
import time
from datetime import datetime

THRESHOLD = 35

while True:
    temperature = random.randint(20, 45)
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("Temperature:", temperature, "°C")

    if temperature > THRESHOLD:
        print("ALERT: High temperature detected! Sending data to cloud...")

        with open("cloud_storage.txt", "a") as cloud:
            cloud.write(f"{current_time}, Temperature: {temperature}°C, ALERT\n")

    else:
        print("Temperature normal. No cloud upload.")

    print("----------------------------------")
    time.sleep(3)
