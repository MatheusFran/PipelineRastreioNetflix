from airflow.decorators import dag, task
from pendulum import datetime
from include.pipeline.extract import extract_data_staging


@dag(
    start_date=datetime(2025, 8, 18),
    schedule='@weekly',
    catchup=False,
)
def pipeline_transform():
    @task()
    def extract():
        top_semanal, info_netflix = extract_data_staging()
        return top_semanal, info_netflix

    @task()
    def transform(top_semanal, info_netflix):
        return 0

    @task()
    def load():
        return 0
