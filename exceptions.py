"""
exceptions.py
-------------
Custom exceptions so the CLI can distinguish "city not found" from
network problems, bad API keys, or other unexpected failures.
"""


class WeatherAppError(Exception):
    """Base class for all expected application errors."""
    pass


class CityNotFoundError(WeatherAppError):
    """Raised when the API can't find the requested city."""
    pass


class APIKeyError(WeatherAppError):
    """Raised when the API key is missing or invalid."""
    pass


class NetworkError(WeatherAppError):
    """Raised when the request fails due to connectivity issues or timeouts."""
    pass


class APIError(WeatherAppError):
    """Raised for any other non-2xx response from the weather API."""
    pass
