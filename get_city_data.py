import pandas as pd
import requests
import json
import os

if not os.path.exists('City Weather'):
    os.mkdir('City Weather')

api_key = 'c946f69a4b28469982c65708261102'

df=pd.read_excel('Cities-List.xlsx')

cities=df['City']

for city in cities:
    print('Collecting data for', {city})
    api_url = f'http://api.weatherapi.com/v1/current.json?key=c946f69a4b28469982c65708261102&q={city}&aqi=yes'
    response = requests.get(api_url)
    data = response.json()
    print(data)

    with open(f'City Weather/{city}.json', 'w') as f:
        json.dump(data, f,indent=2)
