import requests
import json
import pandas as pd
url = "https://web.archive.org/web/20240929211114/https://fruityvice.com/api/fruit/all"
data = requests.get(url)
#results=json.loads(data.text)
#print(data.json())
results=data.json()

#pd.DataFrame(results)
df=pd.DataFrame(results)
#print(df.head())

df2=pd.json_normalize(results)
print(df2.head())

#Quit columns
df2.drop(columns=["id","nutritions.fat"],inplace=True)
print(df2.head())