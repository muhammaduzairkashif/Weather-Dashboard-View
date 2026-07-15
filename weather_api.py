"""
weather_api.py
--------------
Thin wrapper around the OpenWeatherMap "current weather" endpoint.
Handles the HTTP call, status-code interpretation, and JSON parsing,
raising clear custom exceptions instead of letting requests' raw
errors leak into the CLI layer.
"""

import requests

from config import BASE_URL, REQUEST_TIMEOUT, require_api_key
from exceptions import APIError, CityNotFoundError, NetworkError
from models import WeatherResult


def fetch_weather(city: str, units: str = "metric") -> WeatherResult:
    """
    Fetch current weather for a city name.
    units: 'metric' (Celsius, m/s) or 'imperial' (Fahrenheit, mph).
    """
    api_key = require_api_key()
    city = city.strip()

    params = {
        "q": city,
        "appid": api_key,
        "units": units,
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=REQUEST_TIMEOUT)
    except requests.exceptions.Timeout:
        raise NetworkError("The request timed out. Check your internet connection and try again.")
    except requests.exceptions.ConnectionError:
        raise NetworkError("Could not connect to the weather service. Check your internet connection.")
    except requests.exceptions.RequestException as e:
        raise NetworkError(f"Network error: {e}")

    if response.status_code == 200:
        return WeatherResult.from_api_response(response.json())

    if response.status_code == 404:
        raise CityNotFoundError("City not found.")

    if response.status_code == 401:
        raise APIError("Invalid API key. Double-check your .env file.")

    # Any other non-2xx status
    try:
        message = response.json().get("message", response.text)
    except ValueError:
        message = response.text
    raise APIError(f"Weather service returned an error ({response.status_code}): {message}")
