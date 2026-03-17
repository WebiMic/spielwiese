from airflow.sdk import dag, task
from datetime import datetime

@dag(
    dag_id="mein_erster_dag",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
)
def mein_erster_dag():

    @task
    def sag_hallo():
        print("Hallo von meinem ersten DAG!")

    @task
    def sag_tschuess():
        print("Tschüss!")

    sag_hallo() >> sag_tschuess()

mein_erster_dag()