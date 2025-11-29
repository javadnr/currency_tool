# currency_converter/types.py
from typing import NewType

Currency = NewType("Currency", str)

def normalize_currency(code: str) -> Currency:
    if not code or not isinstance(code, str):
        raise ValueError("currency must be a non-empty string")
    return Currency(code.strip().upper())
