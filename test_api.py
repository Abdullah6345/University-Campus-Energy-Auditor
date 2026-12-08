
import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 29.3956,
    "longitude": 71.6836,
    "current": [
        "temperature_2m",
        "relative_humidity_2m",
        "apparent_temperature",
        "precipitation",
        "wind_speed_10m"
    ],
    "timezone": "auto"
}

try:
    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()
    weather = data["current"]

    print("BAHAWALPUR LIVE WEATHER DATA")
    print("----------------------------")
    print("Time:", weather["time"])
    print("Temperature:", weather["temperature_2m"], "°C")
    print("Humidity:", weather["relative_humidity_2m"], "%")
    print("Feels Like:", weather["apparent_temperature"], "°C")
    print("Precipitation:", weather["precipitation"], "mm")
    print("Wind Speed:", weather["wind_speed_10m"], "km/h")

    print("\nAPI connected successfully!")

except requests.exceptions.RequestException as e:
    print("API connection error:", e)

except (KeyError, ValueError) as e:
    print("Data error:", e)
