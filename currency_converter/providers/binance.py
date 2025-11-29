# currency_converter/providers/binance.py
import httpx
from typing import Optional

from .base import Provider
from ..types import Currency
from ..exceptions import ProviderError

class BinanceProvider(Provider):
    name = "binance"
    BASE = "https://api.binance.com"

    def _symbol(self, a: str, b: str) -> str:
        # Binance expects e.g. BTCUSDT
        return f"{a}{b}"

    def _try_symbols(self, a: str, b: str):
        # Try common variants: a+b (BTCUSDT), a+USDT then a+USD? We'll try direct pair.
        yield self._symbol(a, b)
        # fallback to USDT quote if converting crypto->fiat pair
        if b == "USD":
            yield f"{a}USDT"
        if a == "USD":
            yield f"USDT{b}"

    def get_rate(self, from_cur: Currency, to_cur: Currency) -> Optional[float]:
        a = from_cur
        b = to_cur
        with httpx.Client(timeout=5.0) as client:
            for symbol in self._try_symbols(a, b):
                url = f"{self.BASE}/api/v3/ticker/price"
                try:
                    resp = client.get(url, params={"symbol": symbol})
                    if resp.status_code != 200:
                        continue
                    data = resp.json()
                    price = float(data.get("price"))
                    return price
                except Exception as e:
                    # Don't stop entire library if one request fails; try next symbol.
                    continue
        return None

    async def aget_rate(self, from_cur: Currency, to_cur: Currency) -> Optional[float]:
        a = from_cur
        b = to_cur
        async with httpx.AsyncClient(timeout=5.0) as client:
            for symbol in self._try_symbols(a, b):
                url = f"{self.BASE}/api/v3/ticker/price"
                try:
                    resp = await client.get(url, params={"symbol": symbol})
                    if resp.status_code != 200:
                        continue
                    data = resp.json()
                    price = float(data.get("price"))
                    return price
                except Exception:
                    continue
        return None
