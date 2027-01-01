import os
from langchain_google_community import GooglePlacesAPIWrapper, GooglePlacesTool
from langchain_tavily import TavilySearch


def _ensure_tavily_api_key() -> None:
    """Support TAVILY_API_KEY and fallback to misspelled TAVILAY_API_KEY if present."""
    if not os.getenv("TAVILY_API_KEY"):
        fallback = os.getenv("TAVILAY_API_KEY")
        if fallback:
            os.environ["TAVILY_API_KEY"] = fallback


class GooglePlaceSearchTool:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.places_wrapper = None
        self.places_tool = None
        self.init_error = None
        if api_key and not api_key.startswith("your-"):
            try:
                self.places_wrapper = GooglePlacesAPIWrapper(gplaces_api_key=api_key)
                self.places_tool = GooglePlacesTool(api_wrapper=self.places_wrapper)
            except Exception as e:
                self.init_error = e

    def _run_search(self, query: str) -> str:
        if not self.places_tool:
            reason = self.init_error or "GPLACES_API_KEY is missing or invalid."
            raise ValueError(f"Google Places unavailable: {reason}")
        return self.places_tool.run(query)

    def google_search_attractions(self, place: str):
        """Search for attractions in the specified place."""
        return self._run_search(f"top attractive places in and around {place}")

    def google_search_restaurants(self, place: str):
        """Search for available restaurants in the specified place using Google Places API."""
        return self._run_search(f"what are the top 10 restaurants and eateries in and around {place}?")

    def google_search_activity(self, place: str):
        """Search for popular activities in the specified place using Google Places API."""
        return self._run_search(f"Activities in and around {place}")

    def google_search_transportation(self, place: str):
        """Search for available modes of transportation in the specified place using Google Places API."""
        return self._run_search(f"What are the different modes of transportations available in {place}")


class TavilyPlaceSearchTool:
    def __init__(self):
        _ensure_tavily_api_key()

    def _search(self, query: str):
        _ensure_tavily_api_key()
        if not os.getenv("TAVILY_API_KEY"):
            raise ValueError("TAVILY_API_KEY is not set in the environment.")
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": query})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result

    def tavily_search_attractions(self, place: str):
        """Search for attractions in the specified place using TavilySearch."""
        return self._search(f"top attractive places in and around {place}")

    def tavily_search_restaurants(self, place: str):
        """Search for available restaurants in the specified place using TavilySearch."""
        return self._search(f"what are the top 10 restaurants and eateries in and around {place}?")

    def tavily_search_activity(self, place: str):
        """Search for popular activities in the specified place using TavilySearch."""
        return self._search(f"activities in and around {place}")

    def tavily_search_transportation(self, place: str):
        """Search for available modes of transportation in the specified place using TavilySearch."""
        return self._search(f"What are the different modes of transportations available in {place}?")
