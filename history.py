"""
history.py
----------
Persists weather searches to a local JSON file so past lookups
survive between runs. Kept as plain JSON (rather than a database)
since it's a simple append-only log of small records.
"""

import json
from typing import List

from config import HISTORY_FILE
from models import WeatherResult

MAX_HISTORY_ENTRIES = 100


def _load_raw() -> List[dict]:
    if not HISTORY_FILE.exists():
        return []
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        # Corrupted or unreadable history shouldn't crash the app.
        return []


def save_search(result: WeatherResult) -> None:
    entries = _load_raw()
    entries.append(result.to_dict())
    entries = entries[-MAX_HISTORY_ENTRIES:]  # keep the file bounded
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)


def load_history() -> List[dict]:
    """Most recent search first."""
    return list(reversed(_load_raw()))


def clear_history() -> None:
    if HISTORY_FILE.exists():
        HISTORY_FILE.unlink()
