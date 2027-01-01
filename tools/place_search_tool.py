import os
from typing import List

from dotenv import load_dotenv
from langchain.tools import tool

from utils.place_info_search import GooglePlaceSearchTool, TavilyPlaceSearchTool


class PlaceSearchTool:
    def __init__(self):
        load_dotenv()
        self.google_api_key = os.environ.get("GPLACES_API_KEY")
        self.google_places_search = GooglePlaceSearchTool(self.google_api_key)
        self.tavily_search = TavilyPlaceSearchTool()
        self.place_search_tool_list = self._setup_tools()

    def _search_with_fallback(self, place: str, label: str, google_fn, tavily_fn) -> str:
        google_err = None
        try:
            google_result = google_fn(place)
            if google_result:
                return f"Following are the {label} of {place} as suggested by Google: {google_result}"
        except Exception as e:
            google_err = e

        try:
            tavily_result = tavily_fn(place)
            if google_err:
                return (
                    f"Google search failed due to: {google_err}.\n"
                    f"Following are the {label} of {place}: {tavily_result}"
                )
            return f"Following are the {label} of {place}: {tavily_result}"
        except Exception as e:
            return (
                f"Could not find {label} for {place}. "
                f"Google error: {google_err or 'no results'}; Tavily error: {e}"
            )

    def _setup_tools(self) -> List:
        """Setup all tools for the places search tool."""

        @tool
        def search_attractions(place: str) -> str:
            """Search attractions of a place."""
            return self._search_with_fallback(
                place,
                "attractions",
                self.google_places_search.google_search_attractions,
                self.tavily_search.tavily_search_attractions,
            )

        @tool
        def search_restaurants(place: str) -> str:
            """Search restaurants of a place."""
            return self._search_with_fallback(
                place,
                "restaurants",
                self.google_places_search.google_search_restaurants,
                self.tavily_search.tavily_search_restaurants,
            )

        @tool
        def search_activities(place: str) -> str:
            """Search activities of a place."""
            return self._search_with_fallback(
                place,
                "activities",
                self.google_places_search.google_search_activity,
                self.tavily_search.tavily_search_activity,
            )

        @tool
        def search_transportation(place: str) -> str:
            """Search transportation of a place."""
            return self._search_with_fallback(
                place,
                "modes of transportation",
                self.google_places_search.google_search_transportation,
                self.tavily_search.tavily_search_transportation,
            )

        return [
            search_attractions,
            search_restaurants,
            search_activities,
            search_transportation,
        ]
