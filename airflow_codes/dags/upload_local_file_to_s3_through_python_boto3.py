import os 
import boto3
from datetime import datetime
from airflow import DAG
from airflow.operators.python_operator import PythonOperator

def upload_indication_file_to_s3():
    current_datetime = datetime.now()
    bucket_name='salesinputsource'
    filename=f"VW_PROJECT_INDICATION_FLAT_{current_datetime}.csv"
    Indication_file=os.path.dirname(os.path.dirname(os.path.dirname(__file__)))+"/sources/VW_PROJECT_INDICATION_FLAT.csv"

    client=boto3.client('s3')
    # When you upload an object with a key like myfolder/myfile.txt, S3 automatically creates the myfolder/ prefix if it doesn't already exist
    client.upload_file(Indication_file,bucket_name,f"csv/{filename}")


with DAG(
    dag_id='s3_upload_sourcefile_through_boto3',
) as dag:
    
    task=PythonOperator(
        task_id='upload_local_file_to_s3_through_python_boto3',
        python_callable=upload_indication_file_to_s3
    )



    