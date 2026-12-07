import csv
from pathlib import Path
from statistics import mean
from typing import Any, TextIO

try:
    from .utils import load_json
    from .task3_complex_weather_analysis import analyze_daily_weather
except ImportError:
    from utils import load_json
    from task3_complex_weather_analysis import analyze_daily_weather


def summarize_weather_data(data: list[dict[str, Any]]) -> dict[str, float]:
    """Calculate aggregate statistics and event counts."""
    if not data:
        raise ValueError("Weather data must contain at least one day")
    analyzed = [analyze_daily_weather(day) for day in data]
    return {
        "average_max_temp": mean(day["max_temperature"] for day in data),
        "average_min_temp": mean(day["min_temperature"] for day in data),
        "total_precipitation": sum(day["precipitation"] for day in data),
        "average_wind_speed": mean(day["wind_speed"] for day in data),
        "average_humidity": mean(day["humidity"] for day in data),
        "hot_days": sum(day["is_hot_day"] for day in analyzed),
        "windy_days": sum(day["is_windy_day"] for day in analyzed),
        "rainy_days": sum(day["is_rainy_day"] for day in analyzed),
    }


def export_to_csv(data: list[dict[str, Any]], file: str | Path | TextIO) -> None:
    """Write daily weather and derived indicators to a path or open stream."""
    headers = ["Date", "Max Temperature", "Min Temperature", "Precipitation", "Wind Speed",
               "Humidity", "Weather Description", "Is Hot Day", "Is Windy Day", "Is Rainy Day"]
    keys = ["date", "max_temperature", "min_temperature", "precipitation", "wind_speed",
            "humidity", "weather_description", "is_hot_day", "is_windy_day", "is_rainy_day"]

    def write_data(stream: TextIO) -> None:
        writer = csv.writer(stream)
        writer.writerow(headers)
        for day in data:
            analysis = analyze_daily_weather(day)
            writer.writerow([analysis[key] for key in keys])

    if hasattr(file, "write"):
        write_data(file)
    else:
        with open(file, "w", newline="", encoding="utf-8") as stream:
            write_data(stream)


if __name__ == "__main__":
    days = load_json(Path(__file__).with_name("tokyo_weather_complex.json"))["daily"]
    for key, value in summarize_weather_data(days).items():
        print(f"{key}: {value}")
    export_to_csv(days, "tokyo_weather_summary.csv")
    print("Saved tokyo_weather_summary.csv")
