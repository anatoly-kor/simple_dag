from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator


with DAG(
    dag_id="hello_world_bash",
    start_date=datetime(2025, 1, 1),
    schedule_interval="@once",
    catchup=False,
) as dag:

    hello = BashOperator(
        task_id="print_hello",
        bash_command='echo "hello world"'
    )
