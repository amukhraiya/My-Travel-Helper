import requests


class CurrencyConverter:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest"

    def convert(self, amount: float, from_currency: str, to_currency: str) -> float:
        """Convert the amount from one currency to another."""
        if not self.api_key:
            raise ValueError("EXCHANGE_RATE_API_KEY is not set in the environment.")
        from_curr = from_currency.strip().upper()
        to_curr = to_currency.strip().upper()
        url = f"{self.base_url}/{from_curr}"
        response = requests.get(url, timeout=15)
        if response.status_code != 200:
            try:
                detail = response.json()
            except ValueError:
                detail = response.text
            raise RuntimeError(f"Exchange rate API call failed ({response.status_code}): {detail}")
        rates = response.json()["conversion_rates"]
        if to_curr not in rates:
            raise ValueError(f"{to_curr} not found in exchange rates.")
        return amount * rates[to_curr]
