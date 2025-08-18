import requests
from dotenv import load_dotenv
import os

load_dotenv()

base_url = os.getenv('TMDB_BASE_URL')
bearer_token = os.getenv('TMDB_BEARER_TOKEN')

def getInfoSeries(list_series):
    list_infoSeries = []
    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {bearer_token}"
    }

    for serie in list_series:
        full_url = f'{base_url}?query={serie}&include_adult=false&language=pt-BR&page=1'
        response = requests.get(url=full_url, headers=headers)
        list_infoSeries.append(response.json())

    return list_infoSeries
