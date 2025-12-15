# Weather Chatbot

Users can ask weather questions in natural language, and the system returns real-time weather information.

---

## Tech Stack
- Frontend: React
- Backend: FastAPI
- AI: LangChain + OpenRouter
- Weather API: OpenWeather

---

## Project Structure

backend/ → FastAPI backend
frontend/ → React frontend

---

## Environment Variables

Create a `.env` file inside the `backend` folder:

OPENROUTER_API_KEY=your_openrouter_key
OPENAI_API_KEY=your_openrouter_key
WEATHER_API_KEY=your_weather_api_key

---

## How to Run

### Backend
cd backend
python -m uvicorn main:app --reload

### Frontend
cd frontend
npm start

---

## Example
User: What's the weather of Pune today?
Bot: The weather in Pune is 22°C with clear sky.

---

## Author
Ajinkya Bhosale
