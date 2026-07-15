"""
models.py
---------
Data class representing a parsed weather result. Keeping this
separate from the raw JSON means the rest of the app works with
clean attributes instead of nested dict lookups.
"""

from dataclasses import dataclass
from datetime import datetime, timezone, timedelta


@dataclass
class WeatherResult:
    city: str
    country: str
    temperature: float
    feels_like: float
    humidity: int
    pressure: int
    wind_speed: float
    description: str
    sunrise: str
    sunset: str
    searched_at: str = ""

    @classmethod
    def from_api_response(cls, data: dict) -> "WeatherResult":
        """Parse the raw OpenWeatherMap /weather JSON payload."""
        tz_offset = data.get("timezone", 0)  # seconds offset from UTC
        local_tz = timezone(timedelta(seconds=tz_offset))

        def fmt_time(unix_ts: int) -> str:
            return datetime.fromtimestamp(unix_ts, tz=local_tz).strftime("%H:%M")

        return cls(
            city=data["name"],
            country=data.get("sys", {}).get("country", ""),
            temperature=data["main"]["temp"],
            feels_like=data["main"]["feels_like"],
            humidity=data["main"]["humidity"],
            pressure=data["main"]["pressure"],
            wind_speed=data.get("wind", {}).get("speed", 0.0),
            description=data["weather"][0]["description"].title(),
            sunrise=fmt_time(data["sys"]["sunrise"]),
            sunset=fmt_time(data["sys"]["sunset"]),
            searched_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        )

    def to_dict(self) -> dict:
        return self.__dict__.copy()
