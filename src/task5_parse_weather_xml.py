import csv
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any


def parse_weather_xml(xml_file: str) -> list[dict[str, Any]]:
    """Read XML weather observations with numeric measurements."""
    root = ET.parse(xml_file).getroot()
    return [
        {
            "date": day.findtext("date"),
            "temperature": float(day.findtext("temperature")),
            "humidity": int(day.findtext("humidity")),
            "precipitation": float(day.findtext("precipitation")),
        }
        for day in root.findall("day")
    ]


def save_to_csv(data: list[dict[str, Any]], filename: str = "parsed_weather_data.csv") -> None:
    """Export parsed observations to CSV."""
    keys = ["date", "temperature", "humidity", "precipitation"]
    with open(filename, "w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["Date", "Temperature", "Humidity", "Precipitation"])
        writer.writerows([row[key] for key in keys] for row in data)


if __name__ == "__main__":
    data = parse_weather_xml(Path(__file__).with_name("weather_data.xml"))
    save_to_csv(data)
    print("Saved parsed_weather_data.csv")
