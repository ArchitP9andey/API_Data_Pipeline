import pandas as pd
import json
import os


l = []
filenames = os.listdir('City Weather')
for filename in filenames:
    with open(f"City Weather/{filename}",'r') as f:
        data = json.load(f)
        l.append(data)

df = pd.json_normalize(l,sep='_')
df.to_csv('India_City_Weather.csv')