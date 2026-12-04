#!/usr/bin/env bash
set -euo pipefail
# Run against an already running disposable demo stack.
for attempt in $(seq 1 60); do
    if docker compose exec -T airflow airflow dags list --output json | grep -q traffic_elt; then
        break
    fi
    sleep 2
done
docker compose exec -T airflow airflow dags unpause traffic_elt
for run in 1 2; do
    run_id="smoke-$(date +%s)-${run}"
    docker compose exec -T airflow airflow dags trigger traffic_elt --run-id "$run_id"
    state=""
    for attempt in $(seq 1 60); do
        state=$(docker compose exec -T metadata psql -U airflow -d airflow -Atc             "SELECT state FROM dag_run WHERE dag_id = 'traffic_elt' AND run_id = '$run_id'")
        if [[ "$state" == success || "$state" == failed ]]; then
            break
        fi
        sleep 2
    done
    [[ "$state" == success ]]
    counts=$(docker compose exec -T warehouse psql -U traffic -d traffic -Atc         'SELECT (SELECT count(*) FROM raw.vehicles), (SELECT count(*) FROM analytics.feature)')
    [[ "$counts" == '3|4' ]]
    printf 'Run %s loaded 3 vehicles and 4 observations\n' "$run_id"
done
