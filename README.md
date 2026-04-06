# clear-skies

Hourly weather forecast pipeline for Watford using Open-Meteo. Focus is on clear skies for astrophotography.

## Setup

```bash
pip install meltano
meltano install
```

## Run

Fetch forecast data and deduplicate output:

```bash
meltano run weather-hourly
```

Output is written to `output/weather_hourly.jsonl`, keyed on `location_name` + `time`. Each run keeps the latest forecast for each hour.
