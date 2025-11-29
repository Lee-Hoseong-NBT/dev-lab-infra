from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator


def hello_python():
    print("Hello PythonOperator!")


with DAG(
    dag_id="example_basic_hello_dag",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,   # 수동 실행
    catchup=False,
    tags=["example", "test"],
) as dag:

    bash_task = BashOperator(
        task_id="hello_bash_operator",
        bash_command='echo "Hello BashOperator!"',
    )

    python_task = PythonOperator(
        task_id="hello_python_operator",
        python_callable=hello_python,
    )

    bash_task >> python_task

