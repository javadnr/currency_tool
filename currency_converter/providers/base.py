# currency_converter/providers/base.py
from abc import ABC, abstractmethod
from typing import Optional

from ..types import Currency

class Provider(ABC):
    name: str = "base"

    @abstractmethod
    def get_rate(self, from_cur: Currency, to_cur: Currency) -> Optional[float]:
        """Sync method. Returns exchange rate or None."""
        raise NotImplementedError

    @abstractmethod
    async def aget_rate(self, from_cur: Currency, to_cur: Currency) -> Optional[float]:
        """Async method. Returns exchange rate or None."""
        raise NotImplementedError
