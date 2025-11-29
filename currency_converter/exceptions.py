# currency_converter/exceptions.py
class CurrencyConverterError(Exception):
    """Base for all library exceptions."""

class ProviderError(CurrencyConverterError):
    """Raised when a provider returns an error or unexpected result."""

class RateNotFoundError(CurrencyConverterError):
    """Raised when rate for a given pair cannot be found."""

class ConversionError(CurrencyConverterError):
    """Raised when conversion cannot be performed."""
