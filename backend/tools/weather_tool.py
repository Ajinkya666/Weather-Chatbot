# tools/weather_tool.py
import requests
from langchain.tools import tool
import os

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

@tool
def get_weather(city: str) -> str:
    """Get current weather of a city"""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    response = requests.get(url).json()

    if response.get("cod") != 200:
        return "City not found"

    temp = response["main"]["temp"]
    desc = response["weather"][0]["description"]

    return f"The weather in {city} is {temp}°C with {desc}."
