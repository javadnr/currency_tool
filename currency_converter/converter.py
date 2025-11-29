# currency_converter/converter.py
from typing import List, Optional
from .types import normalize_currency, Currency
from .exceptions import RateNotFoundError, ConversionError
from .providers.base import Provider
from .providers.binance import BinanceProvider

class Converter:
    def __init__(self,):
        self.providers : List[Provider] = [BinanceProvider()]

    def normalize_inputs(self, from_currency: str, to_currency: str) -> tuple[Currency, Currency]:
        from_currency = normalize_currency(from_currency)
        to_currency = normalize_currency(to_currency)
        
        return from_currency, to_currency
    
    def convert(self, from_currency: str, to_currency: str, amount: float = 1.0) -> float:
        from_currency, to_currency = self.normalize_inputs(from_currency, to_currency)
        
        if amount <= 0:
            raise ConversionError("amount must be more than 0")

        # try providers in order
        for provider in self.providers:
            try:
                rate = provider.get_rate(from_currency, to_currency)
            except Exception as exc:
                # provider failed: log or ignore; move to next
                continue
            if rate:
                return rate * amount 

        raise RateNotFoundError(f"Could not find rate for {from_currency} -> {to_currency}")

    async def aconvert(self, from_currency: str, to_currency: str, amount: float = 1.0) -> float:
        from_currency, to_currency = self.normalize_inputs(from_currency, to_currency)

        if amount < 0:
            raise ConversionError("amount must be non-negative")


        for provider in self.providers:
            try:
                rate = await provider.aget_rate(from_currency, to_currency)
            except Exception:
                continue
            if rate:
                return rate * amount

        raise RateNotFoundError(f"Could not find rate for {from_currency} -> {to_currency}")
