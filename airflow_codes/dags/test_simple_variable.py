from airflow import DAG
from airflow.operators.python_operator import PythonOperator

def print_variable(**kwargs):