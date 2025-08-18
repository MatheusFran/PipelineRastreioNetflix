import psycopg2
from dotenv import load_dotenv
import os
from collections import namedtuple

load_dotenv()

db_name = os.getenv('DB_STAGING_NAME')
db_user = os.getenv('DB_STAGING_USER')
db_password = os.getenv('DB_STAGING_PASSWORD')
db_host = os.getenv('DB_STAGING_HOST')
db_port = os.getenv('DB_STAGING_PORT')


def push_raw_data(top_semanal_data, info_netflix_data):
    try:
        conn = psycopg2.connect(
            dbname=db_name,
            user=db_user,
            password=db_password,
            host=db_host,
            port=db_port,
        )

        with conn:
            conn.cursor()
            cursor = conn.cursor()
            if top_semanal_data:
                cursor.executemany("""
                            INSERT INTO stag_topsemanal (id, title, rank, weekly_in_top)
                            VALUES (%s, %s, %s, %s)
                            ON CONFLICT (id) DO NOTHING
                        """, top_semanal_data)

            if info_netflix_data:
                cursor.executemany("""
                            INSERT INTO stag_infonetflix 
                            (id, id_top_serie, name, original_name, original_language, first_air_date,
                             genre_ids, popularity, vote_average, vote_count, origin_country)
                            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                            ON CONFLICT (id) DO NOTHING
                        """, info_netflix_data)

    except Exception as e:
        print(f"Erro ao inserir dados no staging : {e}")
        return e
    finally:
        cursor.close()


def transform_data_for_staging(df1, df2):
    TrendSeries = namedtuple('Serie', ['rank', 'title', 'weeks_in_top'])
    InfoSeries = namedtuple('Info', [
        'id_top_serie', 'name', 'original_name', 'original_language', 'first_air_date', 'genre_ids', 'popularity',
        'vote_average', 'vote_count', 'origin_country'
    ])

    trends = []
    infos = []

    for raw in df1:
        serie = TrendSeries(raw['rank'], raw['title'], raw['weeks_in_top'])
        trends.append(serie)
    for raw in df2["results"][0]:
        info = InfoSeries(

            raw.get('name'),
            raw.get('original_name'),
            raw.get('original_language'),
            raw.get('first_air_date'),
            raw.get('genre_ids'),
            raw.get('popularity'),
            raw.get('vote_average'),
            raw.get('vote_count'),
            raw.get('origin_country')
        )
        infos.append(info)

    return trends, infos
