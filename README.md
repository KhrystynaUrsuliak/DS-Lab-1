# DS Lab 1 — Data Collection and Processing

Completed implementation of the [university lab](https://github.com/UNI-DS/DS-Lab-1).

## Requirements and setup

Python 3.11+, Git and pip. In Windows PowerShell, from the repository root:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On Linux/macOS, use `source venv/bin/activate`. The supplied setup scripts are also available.

## Run all six tasks

```powershell
python src/task1_scrape.py
python src/task2_fetch_tokyo_weather.py
python src/task3_complex_weather_analysis.py
python src/task4_weather_summary_export.py
python src/task5_parse_weather_xml.py
python src/task6_extract_weather_data.py
```

| Task | Method | Output |
| --- | --- | --- |
| 1 | Requests and BeautifulSoup | extracted_wikipedia_data.json |
| 2 | Open-Meteo forecast API | tokyo_weather.json |
| 3 | JSON parsing and weather indicators | Console reports |
| 4 | Summary statistics and CSV export | tokyo_weather_summary.csv |
| 5 | ElementTree XML parsing | parsed_weather_data.csv |
| 6 | Regular expressions and encoding normalization | extracted_weather_data.csv |

Tasks 1 and 2 need an internet connection; the other tasks use the supplied local datasets. Task 2 selects the next forecast day when the API provides multiple days, or the single available day otherwise. All output files are written to the working directory. The weather fixtures are historical examples, not live observations.

Task 3 uses maximum temperature > 30°C, wind speed > 15 km/h, humidity > 70%, and temperature swing > 10°C. Rain is classified as light (0–5 mm, excluding zero), moderate (>5–10 mm) or heavy (>10 mm).

## Tests

The original university tests are preserved.

```powershell
python -m pytest tests/ -v
```

## Interactive dashboard

After running the tasks, start the supplied Streamlit application from the repository root.

```powershell
python -m streamlit run streamlit_app.py
```

The dashboard presents the generated JSON/CSV results and the provided complex weather dataset. If a live request fails, its dashboard section will show that results are missing until the request succeeds.
