import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

db_name = os.getenv('DB_STAGING_NAME')
db_user = os.getenv('DB_STAGING_USER')
db_password = os.getenv('DB_STAGING_PASSWORD')
db_host = os.getenv('DB_STAGING_HOST')
db_port = os.getenv('DB_STAGING_PORT')


def extract_data_staging():
    try:
        conn = psycopg2.connect(
            dbname=db_name,
            user=db_user,
            password=db_password,
            host=db_host,
            port=db_port,
        )

        conn.cursor()
        cursor = conn.cursor()
        cursor.execute("""
                SELECT id, title, rank, weekly_in_top, inserted_at
                FROM stag_topsemanal
                WHERE inserted_at >= NOW() - interval '7 days'
                ORDER BY inserted_at DESC;
            """)
        top_semanal = cursor.fetchall()

        cursor.execute("""
                SELECT id, id_top_serie, name, original_name, original_language,
                       first_air_date, genre_ids, popularity, vote_average,
                       vote_count, origin_country, inserted_at
                FROM stag_infonetflix
                WHERE inserted_at >= NOW() - interval '7 days'
                ORDER BY inserted_at DESC;
            """)
        info_netflix = cursor.fetchall()

        return top_semanal, info_netflix

    except Exception as e:
        print(f"❌ Erro ao extrair dados do staging: {e}")
    finally:
        cursor.close()
