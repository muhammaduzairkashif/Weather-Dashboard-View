"""
cli.py
------
Interactive command-line interface. Handles the menu, user input,
and delegates work to weather_api.py / history.py.

Uses `rich` for nicer output if installed, falls back to plain
print() formatting otherwise.
"""

from exceptions import WeatherAppError
from history import clear_history, load_history, save_search
from models import WeatherResult
from weather_api import fetch_weather

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    RICH_AVAILABLE = True
    console = Console()
except ImportError:
    RICH_AVAILABLE = False
    console = None


def print_line(text: str = ""):
    if RICH_AVAILABLE:
        console.print(text)
    else:
        print(text)


def print_error(text: str):
    if RICH_AVAILABLE:
        console.print(f"[bold red]{text}[/bold red]")
    else:
        print(text)


def print_weather(result: WeatherResult, units: str):
    temp_unit = "°C" if units == "metric" else "°F"
    speed_unit = "m/s" if units == "metric" else "mph"

    lines = [
        f"City:          {result.city}, {result.country}",
        f"Temperature:   {result.temperature:.1f}{temp_unit} (feels like {result.feels_like:.1f}{temp_unit})",
        f"Humidity:      {result.humidity}%",
        f"Pressure:      {result.pressure} hPa",
        f"Wind Speed:    {result.wind_speed} {speed_unit}",
        f"Description:   {result.description}",
        f"Sunrise:       {result.sunrise}",
        f"Sunset:        {result.sunset}",
    ]

    if RICH_AVAILABLE:
        console.print(Panel("\n".join(lines), title=f"Weather in {result.city}", border_style="cyan"))
    else:
        print_line("\n" + "-" * 40)
        for line in lines:
            print_line(line)
        print_line("-" * 40)


def print_history_table(entries):
    if not entries:
        print_line("No search history yet.")
        return

    if RICH_AVAILABLE:
        table = Table(show_header=True, header_style="bold cyan")
        table.add_column("Searched At")
        table.add_column("City")
        table.add_column("Temp")
        table.add_column("Description")
        for e in entries:
            table.add_row(
                e.get("searched_at", "-"),
                f"{e.get('city', '?')}, {e.get('country', '')}",
                f"{e.get('temperature', '?')}",
                e.get("description", "-"),
            )
        console.print(table)
    else:
        print(f"{'Searched At':<20}{'City':<20}{'Temp':<8}Description")
        print("-" * 65)
        for e in entries:
            city_label = f"{e.get('city', '?')}, {e.get('country', '')}"
            print(f"{e.get('searched_at', '-'):<20}{city_label:<20}{str(e.get('temperature', '?')):<8}{e.get('description', '-')}")


def prompt(label: str) -> str:
    return input(f"{label}: ").strip()


def action_search_city(units: str):
    city = prompt("Enter city name")
    if not city:
        print_error("City name cannot be empty.")
        return

    try:
        result = fetch_weather(city, units=units)
    except WeatherAppError as e:
        print_error(str(e))
        return

    print_weather(result, units)
    save_search(result)


def action_view_history():
    print_line("\nWeather History")
    print_line("---------------")
    print_history_table(load_history())


def action_clear_history():
    confirm = prompt("Clear all search history? (y/n)")
    if confirm.lower() == "y":
        clear_history()
        print_line("History cleared.")
    else:
        print_line("Cancelled.")


MENU = """
==============================
   Weather Dashboard
==============================
1. Search city
2. View search history
3. Clear history
4. Toggle units (currently: {units})
0. Exit
"""


def main():
    units = "metric"  # metric = Celsius, imperial = Fahrenheit
    actions = {
        "2": action_view_history,
        "3": action_clear_history,
    }

    while True:
        print_line(MENU.format(units="Celsius" if units == "metric" else "Fahrenheit"))
        choice = prompt("Select an option")

        if choice == "0":
            print_line("Goodbye!")
            break
        elif choice == "1":
            action_search_city(units)
        elif choice == "4":
            units = "imperial" if units == "metric" else "metric"
            print_line(f"Units switched to {'Fahrenheit' if units == 'imperial' else 'Celsius'}.")
        elif choice in actions:
            try:
                actions[choice]()
            except Exception as e:  # safety net so the CLI never crashes outright
                print_error(f"Unexpected error: {e}")
        else:
            print_error("Invalid option, please choose again.")


if __name__ == "__main__":
    main()
