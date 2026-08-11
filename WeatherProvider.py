# modules and global variable
from abc import ABC, abstractmethod
import requests


# abstract class
class WeatherAbstract(ABC):

    @abstractmethod
    def get_current_wether(self, lat, lon):
        pass


# OpenWeather class
class OpenWeatherProvider(WeatherAbstract):

    base_url = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self, api_key):
        self.api_key = api_key

    def get_current_wether(self, lat, lon):
        params = {"lat": lat, "lon": lon, "appid": self.api_key}
        response = requests.get(self.base_url, params=params)
        normalize_data = {
            "temp": response.json()["main"]["temp"] - 273.15,
            "humidity": response.json()["main"]["humidity"],
        }
        return normalize_data


# OpenMeteo class
class OpenMeteoProvider(WeatherAbstract):

    base_url = "https://api.open-meteo.com/v1/forecast"

    def get_current_wether(self, lat, lon):
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m",
        }
        response = requests.get(self.base_url, params=params)
        normalize_data = {
            "temp": response.json()["current"]["temperature_2m"],
            "humidity": response.json()["current"]["relative_humidity_2m"],
        }
        return normalize_data


# running the application
while True:
    api_key = input("enter your OpenWeather API key: ")
    lat = float(input("enter your destination lat: "))
    lon = float(input("enter your destination lon: "))
    try:
        openweather_provider = OpenWeatherProvider(api_key)
        openweather_result = openweather_provider.get_current_wether(lat=lat, lon=lon)
        openmeteo_provider = OpenMeteoProvider()
        openmeteo_result = openweather_provider.get_current_wether(lat=lat, lon=lon)
        break
    except Exception:
        print("invalid API key. please try again.")

print(f"Open Meteo: {openweather_result}")
print(f"Open Weather: {openmeteo_result}")
