from airflow.providers.amazon.aws.transfers.local_to_s3 import LocalFilesystemToS3Operator
from airflow import DAG
from datetime import datetime

with DAG(
    dag_id='Dag1_Upload_Source_To_S3',
) as dag:
    upload_task = LocalFilesystemToS3Operator(
        task_id='DAG1_upload_local_file_to_s3.py',
        filename='/home/cloud/codeplace/sources/VW_PROJECT_INDICATION_FLAT.csv',  # Full path to the local file
        dest_key="s3://salesinputsource/csv/VW_PROJECT_INDICATION_FLAT_{{ ts_nodash }}.csv", #append current datetime in filename
        aws_conn_id='aws_conn_s3',  # The connection ID configured in Airflow
        replace=True, # Overwrite if the file already exists
    )
    upload_task
    