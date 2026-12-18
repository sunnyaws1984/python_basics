import requests
import time

while True:
    try:
        response = requests.get("https://api.github.com", timeout=5)

        if response.status_code == 200:
            print("API Success:", response.status_code)
        else:
            print("API Failed:", response.status_code)

    except Exception as e:
        print("Error:", e)

    time.sleep(1)