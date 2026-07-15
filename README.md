# Weather Dashboard (CLI + OpenWeatherMap API)

A command-line app that fetches live weather data for any city,
with local search history and robust error handling.

## Setup

1. Get a free API key at https://openweathermap.org/api
2. Copy `.env.example` to `.env` and paste your key in:
   ```
   OPENWEATHER_API_KEY=your_key_here
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run it:
   ```bash
   python main.py
   ```

`rich` is optional — if it's not installed, the app automatically
falls back to plain-text output instead of colorized panels/tables.

## Features

- **Search any city** (e.g. `London`, `Karachi`, `Tokyo`, `Paris`)
- **Current weather**: temperature, feels-like, humidity, pressure,
  wind speed, description, sunrise, sunset (in the city's local time)
- **Celsius / Fahrenheit toggle**
- **Search history** saved locally to `search_history.json`
- **Error handling**:
  - Unknown city → `City not found.`
  - Missing/invalid API key → clear setup instructions
  - No internet / timeout → friendly network error message

## Project Structure

```
main.py          Entry point
cli.py           Menu loop and display (rich, with plain-text fallback)
weather_api.py   API client — HTTP call, status codes, error mapping
models.py        WeatherResult dataclass + JSON parsing
history.py       Local JSON-based search history
config.py        Loads OPENWEATHER_API_KEY from .env
exceptions.py    Custom exceptions (CityNotFoundError, APIError, etc.)
```

## Example

```
Enter city name: London

╭─────────────── Weather in London ───────────────╮
│ City:          London, GB                        │
│ Temperature:   18.5°C (feels like 17.9°C)         │
│ Humidity:      72%                                │
│ Pressure:      1012 hPa                           │
│ Wind Speed:    4.6 m/s                             │
│ Description:   Scattered Clouds                   │
│ Sunrise:       06:00                               │
│ Sunset:        21:20                               │
╰────────────────────────────────────────────────────╯
```

```
Enter city name: Atlantis
City not found.
```
