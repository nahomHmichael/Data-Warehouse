from datetime import datetime, timedelta, timezone

from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="traffic_elt",
    start_date=datetime(2024, 1, 1, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
    max_active_runs=1,
    default_args={"retries": 2, "retry_delay": timedelta(seconds=30)},
) as dag:
    load = BashOperator(
        task_id="load_snapshot",
        bash_command='/home/airflow/traffic-venv/bin/python /opt/traffic/warehouse_load.py "$TRAFFIC_INPUT"',
    )
    build = BashOperator(
        task_id="build_warehouse",
        bash_command="/home/airflow/traffic-venv/bin/dbt build --project-dir /opt/traffic/dbt/traffic_dbt --profiles-dir /opt/traffic/dbt",
    )
    load >> build
