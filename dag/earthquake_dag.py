from airflow import DAG
from airflow.operators.python import PythonOperator
from  datetime import datetime
import sys
import os

sys.path.append("/opt/data_analysis/scripts")

from extract import fetch_earthquake_data
from transform import parse_data
from load import load_to_postgres

default_args = {"start_date": datetime(2025, 8, 1)}
conn = {
    "dbname": "airflow",
    "user": "airflow",
    "password": "airflow",
    "host": "postgres"
}

def etl():
    raw = fetch_earthquake_data()
    cleaned = parse_data(raw)
    load_to_postgres(cleaned, conn)

with DAG("earthquake_etl", schedule_interval="@daily", default_args=default_args, catchup=False) as dag:

    run_etl = PythonOperator(
        task_id="run_etl",
        python_callable=etl
    )