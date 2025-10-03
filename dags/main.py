import datetime
import requests
from dotenv import load_dotenv
import os
from bs4 import BeautifulSoup
import logging
import mysql.connector
from airflow import DAG
from airflow.operators.python import PythonOperator

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

load_dotenv()

base_url = os.getenv('TMDB_BASE_URL')
bearer_token = os.getenv('TMDB_BEARER_TOKEN')
netflix_url = os.getenv("NETFLIX_URL")
host_db= os.getenv('DB_HOST')
port_db= os.getenv('DB_PORT')
user_db= os.getenv('DB_USER')
pass_db= os.getenv('DB_PASS')
name_db= os.getenv('DB_NAME')


def get_netflix():
    series = []
    try:
        logging.info(f"Iniciando scraping {netflix_url}")
        response = requests.get(netflix_url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'lxml')
        tbody = soup.find('tbody', class_='css-1vldcne ehtxqvx0')

        if tbody:
            rows = tbody.find_all('tr')
            for row in rows:
                rank_elem = row.find('span', class_='rank')
                title_elem = row.find('button')
                weeks_elem = row.find('td', {'data-uia': 'top10-table-row-weeks'})

                if rank_elem and title_elem and weeks_elem:
                    rank = rank_elem.text.strip()
                    title = title_elem.text.strip()
                    weeks = weeks_elem.text.strip()

                    series.append({
                        'rank': int(rank),
                        'title': title,
                        'weeks_in_top': int(weeks)
                    })
        logging.info(f"Extraídas {len(series)} séries do Netflix Top 10")
    except Exception as e:
        logging.error(f"Erro ao extrair dados: {e}")
    return series


def get_tmdb(list_series):
    list_infoSeries = []
    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {bearer_token}"
    }

    for serie in list_series:
        try:
            title = serie['title']
            full_url = f'{base_url}?query={title}&include_adult=false&language=pt-BR&page=1'
            response = requests.get(url=full_url, headers=headers)
            response.raise_for_status()
            data = response.json()
            results = data.get("results", [])

            if results:
                serie_info = results[0].copy()
                serie_info['rank'] = serie['rank']
                serie_info['weeks_in_top'] = serie['weeks_in_top']
                list_infoSeries.append(serie_info)
                logging.info(f"Série encontrada no TMDB: {title}")

        except requests.exceptions.RequestException as e:
            logging.error(f"Erro ao buscar série {serie.get('title', 'N/A')} no TMDB: {e}")

    return list_infoSeries


def extract_data():
    scraping_data = get_netflix()
    tmdb_data = get_tmdb(scraping_data)
    return {"scraping_data": scraping_data, "tmdb_data": tmdb_data}


def transform_data(**context):
    ti = context['ti']
    data = ti.xcom_pull(task_ids="extract")

    scraping_data = data['scraping_data']
    tmdb_data = data['tmdb_data']

    # index TMDB por título (simples, pode melhorar com normalização)
    tmdb_index = {x['name']: x for x in tmdb_data}

    final_staging = []
    for serie in scraping_data:
        title = serie['title']
        tmdb_info = tmdb_index.get(title, {})

        final_staging.append((
            tmdb_info.get('id'),
            tmdb_info.get('origin_country'),
            tmdb_info.get('original_language'),
            tmdb_info.get('original_name'),
            tmdb_info.get('overview'),
            tmdb_info.get('popularity'),
            tmdb_info.get('first_air_date'),
            tmdb_info.get('name'),
            tmdb_info.get('vote_average'),
            tmdb_info.get('vote_count'),
            title,
            serie['rank'],
            serie['weeks_in_top']
        ))
    return final_staging



def load_data(**context):
    ti = context['ti']
    final_data = ti.xcom_pull(task_ids="transform")

    conn = mysql.connector.connect(
        host=host_db,
        dbname=name_db,
        user=user_db,
        password=pass_db,
        port=port_db
    )
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS series_top10 (
            id INT,
            origin_country TEXT,
            original_language TEXT,
            original_name TEXT,
            overview TEXT,
            popularity FLOAT,
            first_air_date DATE,
            name TEXT,
            vote_average FLOAT,
            vote_count INT,
            title TEXT,
            rank INT,
            weeks_in_top INT
        )
    """)

    cur.executemany(
        """INSERT INTO series_top10 
        (id, origin_country, original_language, original_name, overview, popularity, 
         first_air_date, name, vote_average, vote_count, title, rank, weeks_in_top) 
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
        final_data
    )

    conn.commit()
    cur.close()
    conn.close()


with DAG(
    dag_id="main",
    start_date=datetime.datetime(2023, 1, 1),
    schedule="@weekly",
    catchup=False,
    tags=["netflix","tmdb","ETL"],
) as dag:

    extract = PythonOperator(
        task_id="extract",
        python_callable=extract_data,
    )

    transform = PythonOperator(
        task_id="transform",
        python_callable=transform_data,
    )

    load = PythonOperator(
        task_id="load",
        python_callable=load_data,
    )

    extract >> transform >> load
