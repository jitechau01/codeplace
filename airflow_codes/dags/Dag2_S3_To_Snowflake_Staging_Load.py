from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator

# Define your Snowflake and S3 details
SNOWFLAKE_CONN_ID = 'snowflake_conn_id'
AWS_CONN_ID = 'aws_conn_id' # This is often implicitly used by the S3 stage if you configured a storage integration
SNOWFLAKE_TABLE = 'PROJECT_INDICATION_FLAT'
SNOWFLAKE_STAGE = 'S3_CSV'
S3_FILE_PATH = 's3://salesinputsource/csv/VW_PROJECT_INDICATION_FLAT_20260123T102327.csv'
FILE_FORMAT = "(type = 'CSV', field_delimiter = ',', skip_header = 1)"

default_args = {
    'owner': 'Airflow',
}

with DAG(
    dag_id='Dag2_S3_To_Snowflake_Staging_Load',
    default_args=default_args,
    schedule_interval=None, # Set to your desired schedule (e.g., '@daily')
    catchup=False,
) as dag:

        copy_into_snowflake = SnowflakeOperator(
        task_id='run_copy_into_snowflake',
        sql=""" COPY INTO PROJECT_INDICATION_FLAT FROM @s3_csv/VW_PROJECT_INDICATION_FLAT_20260123T102327.csv 
        FILE_FORMAT = (type='csv' skip_header=1 field_optionally_enclosed_by='"') """,
        snowflake_conn_id='snowflake_conn_id',
    )