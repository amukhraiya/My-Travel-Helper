# Trip Planning Helper

An AI-powered travel planning assistant built with LangGraph, FastAPI, and Streamlit.

## Environment variables

Create a `.env` file in the project root with:

- `GROQ_API_KEY` (default LLM provider)
- `GEMINI_API_KEY` (optional, for the `gemini` provider)
- `OPENWEATHERMAP_API_KEY` (current weather and forecasts)
- `GPLACES_API_KEY` (Google Places search; falls back to Tavily on failure)
- `TAVILY_API_KEY` (fallback place search via Tavily)
- `EXCHANGE_RATE_API_KEY` (currency conversion)

## Running the application

1. Start the FastAPI backend:

```powershell
.\.venv\Scripts\uvicorn.exe main:app --reload
```

2. In a second terminal, start the Streamlit frontend:

```powershell
.\.venv\Scripts\streamlit.exe run streamlit_app.py
```
