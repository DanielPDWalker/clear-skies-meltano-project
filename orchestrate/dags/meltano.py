from __future__ import annotations

import json
import os
import subprocess
from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

project_root = os.environ.get("MELTANO_PROJECT_ROOT", os.getcwd())
meltano_bin = os.path.join(project_root, "venv/bin/meltano")

result = subprocess.run(
    [meltano_bin, "schedule", "list", "--format=json"],
    cwd=project_root,
    stdout=subprocess.PIPE,
    universal_newlines=True,
    check=True,
)
data = json.loads(result.stdout)
schedules = data["schedules"]["job"]

for schedule in schedules:
    dag_id = schedule["name"]

    with DAG(
        dag_id,
        schedule=schedule["interval"],
        start_date=datetime(2026, 4, 6),
        catchup=False,
        tags=["meltano"],
    ) as dag:
        BashOperator(
            task_id="meltano_run",
            bash_command=f"cd {project_root} && {meltano_bin} run {schedule['job']['name']}",
        )
        globals()[dag_id] = dag
