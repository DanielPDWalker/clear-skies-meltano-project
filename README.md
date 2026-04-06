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

## Orchestration

The pipeline runs automatically every 2 hours via Apache Airflow, managed through Meltano's orchestrator plugin. The scheduler runs as a systemd user service so it starts with WSL and requires no manual intervention.

The schedule is defined in `meltano.yml`. `orchestrate/dags/meltano.py` reads those schedules at runtime and registers a DAG for each one, so new schedules are picked up automatically without touching the DAG file.

### First-time setup

Install plugins, copy the service file, and enable it:

```bash
meltano install
cp orchestrate/airflow-clear-skies.service ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now airflow-clear-skies
```

### Verify Airflow has picked up the DAG

```bash
meltano invoke airflow dags list
```

You should see `weather_hourly_schedule` listed with `is_paused` as `None` (active). If the DAG shows as paused, unpause it:

```bash
meltano invoke airflow dags unpause weather_hourly_schedule
```

### Service management

```bash
# Check the scheduler is running
systemctl --user status airflow-clear-skies

# View scheduler logs
journalctl --user -fu airflow-clear-skies

# Stop / start manually
systemctl --user stop airflow-clear-skies
systemctl --user start airflow-clear-skies
```
