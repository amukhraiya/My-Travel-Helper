import os
from typing import List

from dotenv import load_dotenv
from langchain.tools import tool

from utils.currency_converter import CurrencyConverter


class CurrencyConverterTool:
    def __init__(self):
        load_dotenv()
        self.api_key = os.environ.get("EXCHANGE_RATE_API_KEY")
        self.currency_service = CurrencyConverter(self.api_key)
        self.currency_converter_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:
        """Setup all tools for the currency converter tool."""

        @tool
        def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
            """Convert amount from one currency to another."""
            try:
                converted = self.currency_service.convert(amount, from_currency, to_currency)
                return f"{amount} {from_currency.upper()} = {converted:.2f} {to_currency.upper()}"
            except Exception as e:
                return f"Currency conversion failed: {e}"

        return [convert_currency]
