import random
import time
import requests

THRESHOLD = 35
API_KEY = "PUT_YOUR_WRITE_API_KEY_HERE"
URL = "https://api.thingspeak.com/update"

while True:
    temperature = random.randint(20, 45)
    print("Temperature:", temperature, "°C")

    if temperature > THRESHOLD:
        print("ALERT! Sending data to ThingSpeak cloud...")

        payload = {
            "api_key": API_KEY,
            "field1": temperature
        }

        response = requests.post(URL, data=payload)

        if response.status_code == 200:
            print("Data successfully sent to cloud.")
        else:
            print("Cloud upload failed.")

    else:
        print("Temperature normal. No cloud upload.")

    print("----------------------------------")
    time.sleep(15)  # ThingSpeak requires 15 sec minimum
