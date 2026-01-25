from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from airflow.operators.bash import BashOperator 


with DAG(
    dag_id='hello_bash_dag'
    ) as dag:
    
    task=BashOperator(
        task_id='Hello_Bash',
        bash_command='echo "Hello, Airflow!"'
    )
    
    task
    