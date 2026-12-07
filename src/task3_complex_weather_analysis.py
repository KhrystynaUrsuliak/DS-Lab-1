from pathlib import Path
from typing import Any

try:
    from .utils import load_json
except ImportError:
    from utils import load_json


def analyze_daily_weather(day: dict[str, Any], temp_threshold: float = 30,
                          wind_threshold: float = 15, humidity_threshold: float = 70) -> dict[str, Any]:
    """Calculate daily weather indicators using strict thresholds."""
    swing = day["max_temperature"] - day["min_temperature"]
    rain = day["precipitation"]
    severity = "none" if rain <= 0 else "light" if rain <= 5 else "moderate" if rain <= 10 else "heavy"
    return {
        **day,
        "is_hot_day": day["max_temperature"] > temp_threshold,
        "temperature_swing": swing,
        "is_significant_swing": swing > 10,
        "is_windy_day": day["wind_speed"] > wind_threshold,
        "is_uncomfortable_day": day["humidity"] > humidity_threshold,
        "is_rainy_day": rain > 0,
        "rain_severity": severity,
    }


def generate_daily_report(analysis: dict[str, Any]) -> str:
    """Describe the weather and its calculated indicators."""
    a = analysis
    lines = [
        f"Date: {a['date']}",
        f"Weather: {a['weather_description']}",
        f"Temperature: Max {a['max_temperature']}°C, Min {a['min_temperature']}°C (Swing: {a['temperature_swing']}°C)",
    ]
    if a["is_hot_day"]:
        lines.append("It was a hot day.")
    if a["temperature_swing"] > 10:
        lines.append("There was a significant temperature swing.")
    if a["is_windy_day"]:
        lines.append("It was a windy day.")
    if a["is_uncomfortable_day"]:
        lines.append("The humidity made the day uncomfortable.")
    if a["is_rainy_day"]:
        lines.append(f"It was a rainy day: {a.get('rain_severity', 'rain')} ({a['precipitation']} mm).")
    else:
        lines.append("There was no precipitation.")
    return "\n".join(lines)


def summarize_weather_analysis(analyses: list[dict[str, Any]]) -> str:
    """Identify the dates with the greatest weather measurements."""
    if not analyses:
        return "Weather Summary: No data."
    hot = max(analyses, key=lambda a: a["max_temperature"])
    wind = max(analyses, key=lambda a: a["wind_speed"])
    humid = max(analyses, key=lambda a: a["humidity"])
    rain = max(analyses, key=lambda a: a["precipitation"])
    return "\n".join([
        "Weather Summary:",
        f"Hottest day: {hot['date']} with a maximum temperature of {hot['max_temperature']}°C",
        f"Windiest day: {wind['date']} with wind speeds of {wind['wind_speed']} km/h",
        f"Most humid day: {humid['date']} with a humidity level of {humid['humidity']}%",
        f"Rainiest day: {rain['date']} with {rain['precipitation']} mm of precipitation",
    ])


if __name__ == "__main__":
    data = load_json(Path(__file__).with_name("tokyo_weather_complex.json"))
    print(f"{data['city']} ({data['latitude']}, {data['longitude']}) — {data['timezone']}")
    analyses = [analyze_daily_weather(day) for day in data["daily"]]
    for analysis in analyses:
        print(generate_daily_report(analysis), end="\n\n")
    print(summarize_weather_analysis(analyses))
