# Trip Planning Helper

An AI-powered travel planning assistant built with LangGraph, FastAPI, and Streamlit.

## Environment variables

Create a `.env` file in the project root (or configure Streamlit Cloud Secrets) with:

- `GROQ_API_KEY` (default LLM provider)
- `GEMINI_API_KEY` (optional, for the `gemini` provider)
- `OPENWEATHERMAP_API_KEY` (current weather and forecasts)
- `GPLACES_API_KEY` (Google Places search; falls back to Tavily on failure)
- `TAVILY_API_KEY` (fallback place search via Tavily)
- `EXCHANGE_RATE_API_KEY` (currency conversion)

## Running locally

### Standalone Streamlit app (recommended)

```powershell
.\.venv\Scripts\streamlit.exe run streamlit_app.py
```

### With the optional FastAPI backend

1. Start the FastAPI backend:

```powershell
.\.venv\Scripts\uvicorn.exe main:app --reload
```

2. In a second terminal, point Streamlit to the backend:

```powershell
$env:BACKEND_URL="http://localhost:8000"
.\.venv\Scripts\streamlit.exe run streamlit_app.py
```

## Deploying on Streamlit Community Cloud

1. Push this repo to GitHub and select `streamlit_app.py` as the main file path.
2. In **App Settings → Secrets**, add your API keys in TOML format:

```toml
GROQ_API_KEY = "your-groq-api-key"
GEMINI_API_KEY = "your-gemini-api-key"
OPENWEATHERMAP_API_KEY = "your-openweathermap-api-key"
GPLACES_API_KEY = "your-gplaces-api-key"
TAVILY_API_KEY = "your-tavily-api-key"
EXCHANGE_RATE_API_KEY = "your-exchange-rate-api-key"
```

3. Deploy — `streamlit_app.py` runs the LangGraph agent directly in-process (no separate FastAPI server required).
