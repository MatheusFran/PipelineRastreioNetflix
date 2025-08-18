from airflow.decorators import dag, task
from pendulum import datetime
from include.api.netflixTrend import getTop10Series
from include.api.tmdb import getInfoSeries
from include.staging.pushRawData import transform_data_for_staging, push_raw_data
from airflow.utils.dates import days_ago


@dag(
    description='Ingestão de dados - Netflix Tudum + TMDB',
    default_args={
        'owner': 'matheusfrancisco',
        'depends_on_past': False,
        'retries': 1,
    },
    start_date=days_ago(1),
    schedule='@weekly',
    catchup=False,

)
def ingestion_data():
    @task()
    def extract_netflix():
        top_series = getTop10Series()
        series = getInfoSeries(top_series)
        return series, top_series

    @task()
    def push_staging(series, top_series):
        df1, df2 = transform_data_for_staging(series, top_series)
        return push_raw_data(df1, df2)
