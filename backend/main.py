from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel
from agent import llm, tools
from langchain_core.messages import HumanMessage
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    # Ask LLM to extract city name
    extract_prompt = f"""
    Extract the city name from the following user query.
    If no city is found, reply with "NONE".

    Query: {req.message}

    City:
    """

    city_response = llm.invoke([HumanMessage(content=extract_prompt)])
    city = city_response.content.strip()

    if city == "NONE":
        return {"response": "Please ask about the weather of a city."}

    # Call weather tool manually
    weather_result = tools[0].invoke(city)
    return {"response": weather_result}
