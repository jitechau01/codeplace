from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from datetime import timedelta

def print_hello():
    print("Hello, Airflow!")
default_args = {
    'owner': 'airflow',
    'start_date': datetime(2026, 1, 1),
    'retries': 1,               
    'retry_delay': timedelta(minutes=5),
}   

with DAG(
    dag_id='hello_python_dag',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:

    hello_task = PythonOperator(
        task_id='print_hello_task',
        python_callable=print_hello
    )

    hello_task