# clear-skies

Hourly weather forecast pipeline for Watford using Open-Meteo. Focus is on clear skies for astrophotography.

## Setup

```bash
pip install meltano
meltano install
```

## Run

Clear the old weather output and fetch a fresh forecast:

```bash
meltano run weather-hourly
```

Each run first deletes existing `output/weather*.json` and `output/weather*.jsonl` files, then writes a fresh 3-day forecast to the `output/` directory.
