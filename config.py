"""
config.py
---------
Loads configuration (the OpenWeatherMap API key) from a .env file
so the key never has to be hardcoded or committed to source control.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

from exceptions import APIKeyError

BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
HISTORY_FILE = BASE_DIR / "search_history.json"
REQUEST_TIMEOUT = 10  # seconds


def require_api_key() -> str:
    if not API_KEY:
        raise APIKeyError(
            "No API key found. Create a .env file with:\n"
            "  OPENWEATHER_API_KEY=your_key_here\n"
            "Get a free key at https://openweathermap.org/api"
        )
    return API_KEY
