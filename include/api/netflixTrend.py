from bs4 import BeautifulSoup
import requests
from dotenv import load_dotenv
import os

load_dotenv()

netflix_url=os.getenv("NETFLIX_URL")

def getTop10Series():
    series = []

    response = requests.get(netflix_url)
    soup = BeautifulSoup(response.text, 'lxml')

    tbody = soup.find('tbody', class_='css-1vldcne ehtxqvx0')
    rows = tbody.find_all('tr')

    for row in rows:
        rank = row.find('span', class_='rank').text
        title = row.find('button').text
        weeks = row.find('td', {'data-uia': 'top10-table-row-weeks'}).text

        series.append({
            'rank': int(rank),
            'title': title,
            'weeks_in_top': int(weeks)
        })
    return series

