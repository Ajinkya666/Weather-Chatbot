# agent.py
from dotenv import load_dotenv
load_dotenv()

import os
print("OPENAI_API_KEY:", os.getenv("OPENAI_API_KEY"))


import json
from langchain_community.chat_models import ChatOpenAI
from langchain.tools import tool
import requests

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

@tool
def get_weather(city: str) -> str:
    """Get current weather of a city"""
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={WEATHER_API_KEY}&units=metric"
    )
    res = requests.get(url).json()

    if res.get("cod") != 200:
        return "City not found"

    temp = res["main"]["temp"]
    desc = res["weather"][0]["description"]

    return f"The weather in {city} is {temp}°C with {desc}."

llm = ChatOpenAI(
    openai_api_base="https://openrouter.ai/api/v1",
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
    model="meta-llama/llama-3-8b-instruct",
)

tools = [get_weather]
