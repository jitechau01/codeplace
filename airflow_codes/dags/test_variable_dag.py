from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.models import Variable



snowflake_conn_values = Variable.get(
        "snowflake_conn_values",
        deserialize_json=True,
        default_var=None
    )

with DAG(
    dag_id='test_variable_dag'
) as dag:
    
    task = BashOperator(
        task_id='print_snowflake_conn_values',
        bash_command=f'echo "{snowflake_conn_values}"'
    )
    
    task