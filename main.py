import pandas as pd
import requests
import json

api_key = 'c946f69a4b28469982c65708261102'

api_url  = 'http://api.weatherapi.com/v1/current.json?key=c946f69a4b28469982c65708261102&q=London&aqi=yes'

response = requests.get(api_url)

json_data = response.json()

with open('weather.json', 'w') as f:
    json.dump(json_data, f,indent=2)

with open('weather.json','r') as f:
    data = json.load(f)

df = pd.json_normalize(data)
df.to_csv('weather_api.csv')