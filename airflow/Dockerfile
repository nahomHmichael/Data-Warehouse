FROM apache/airflow:2.10.5-python3.11
RUN python -m venv /home/airflow/traffic-venv && /home/airflow/traffic-venv/bin/pip install --no-cache-dir "dbt-core==1.9.1" "dbt-postgres==1.9.1" "psycopg[binary]==3.2.9"
COPY warehouse_load.py trajectory.py /opt/traffic/
COPY airflow/dags/traffic_elt.py /opt/traffic/airflow/dags/
COPY dbt/profiles.yml /opt/traffic/dbt/
COPY dbt/traffic_dbt/dbt_project.yml /opt/traffic/dbt/traffic_dbt/
COPY dbt/traffic_dbt/models /opt/traffic/dbt/traffic_dbt/models/
COPY data/sample.csv /opt/traffic/data/
