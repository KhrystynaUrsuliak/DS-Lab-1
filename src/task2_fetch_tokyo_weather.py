import requests
from typing import Any

try:
    from .utils import save_to_json
except ImportError:
    from utils import save_to_json


def fetch_weather_data() -> dict[str, Any]:
    """Fetch Tokyo's maximum temperature forecast for the next day."""
    url = ("https://api.open-meteo.com/v1/forecast?latitude=35.6895&longitude=139.6917"
           "&daily=temperature_2m_max&timezone=Asia/Tokyo")
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    daily = response.json()["daily"]
    dates = daily["time"]
    temperatures = daily["temperature_2m_max"]
    if not dates or len(dates) != len(temperatures):
        raise ValueError("Missing or inconsistent forecast data")
    index = 1 if len(dates) > 1 else 0
    return {"date": dates[index], "max_temperature": temperatures[index]}


if __name__ == "__main__":
    result = fetch_weather_data()
    save_to_json(result, "tokyo_weather.json")
    print(result)
