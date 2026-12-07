import csv
import re
import unicodedata
from pathlib import Path
from typing import Any


def clean_text(line: str) -> str:
    """Normalize whitespace, minus signs and non-ASCII unit characters."""
    line = unicodedata.normalize("NFKC", line).replace("\u2212", "-")
    return line.encode("ascii", "ignore").decode("ascii").strip()


def extract_weather_data(text_file: str) -> list[dict[str, Any]]:
    """Extract structured weather records from text using regular expressions."""
    number = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)"
    pattern = re.compile(
        rf"Date:\s*(\d{{4}}-\d{{2}}-\d{{2}}),\s*"
        rf"Max Temp:\s*({number})\s*C,\s*"
        rf"Min Temp:\s*({number})\s*C,\s*"
        rf"Humidity:\s*(\d+)\s*%,\s*"
        rf"Precipitation:\s*({number})\s*mm",
        re.IGNORECASE,
    )
    data = []
    with open(text_file, "r", encoding="utf-8-sig") as stream:
        for line in stream:
            cleaned = clean_text(line)
            if not cleaned:
                continue
            match = pattern.fullmatch(cleaned)
            if not match:
                raise ValueError(f"Invalid weather report line: {cleaned}")
            date, maximum, minimum, humidity, precipitation = match.groups()
            data.append({
                "date": date,
                "max_temperature": float(maximum),
                "min_temperature": float(minimum),
                "humidity": int(humidity),
                "precipitation": float(precipitation),
            })
    return data


def save_to_csv(data: list[dict[str, Any]], filename: str = "extracted_weather_data.csv") -> None:
    """Write extracted records to a CSV file."""
    keys = ["date", "max_temperature", "min_temperature", "humidity", "precipitation"]
    with open(filename, "w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["Date", "Max Temperature", "Min Temperature", "Humidity", "Precipitation"])
        writer.writerows([row[key] for key in keys] for row in data)


if __name__ == "__main__":
    data = extract_weather_data(Path(__file__).with_name("weather_report.txt"))
    save_to_csv(data)
    print("Saved extracted_weather_data.csv")
