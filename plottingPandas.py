import requests
import pandas as pd
import matplotlib.pyplot as plt
import io

URL='https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/Canada.xlsx'
response=requests.get(URL)
file_bytes=io.BytesIO(response.content)
df=pd.read_excel(file_bytes,
    sheet_name='Canada by Citizenship',
    skiprows=range(20),
    skipfooter=2
)
print(df.head())