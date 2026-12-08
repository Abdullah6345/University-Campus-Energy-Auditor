
import requests
import json
import os

API_URL = "https://api.open-meteo.com/v1/forecast"

PARAMS = {
    "latitude": 29.3956,
    "longitude": 71.6836,
    "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,wind_speed_10m"
}

BACKUP_FILE = "weather_backup.json"


def get_weather():

    try:
        response = requests.get(API_URL, params=PARAMS, timeout=10)
        response.raise_for_status()

        weather_data = response.json()

        with open(BACKUP_FILE, "w") as file:
            json.dump(weather_data, file, indent=4)

        print("Live weather data received!")
        print("Backup saved successfully!")

        return weather_data

    except Exception as e:
        print("Internet/API error:", e)

        if os.path.exists(BACKUP_FILE):
            with open(BACKUP_FILE, "r") as file:
                weather_data = json.load(file)

            print("Using offline weather backup!")
            return weather_data

        print("No offline backup available!")
        return None


if __name__ == "__main__":
    weather = get_weather()

    if weather:
        print("\nWeather Information:")
        print(weather["current"])
