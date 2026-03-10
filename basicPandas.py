import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json

from js import fetch
import io

URL = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/Canada.xlsx'

async def download_excel(url):
    response = await fetch(url)
    text = await response.text()
    return io.StringIO(text)

excel_file = download_excel(URL)
df = pd.read_excel(
    text,
    sheet_name='Canada by Citizenship',
    skiprows=range(20),
    skipfooter=2
)
print('Data downloaded and read into a dataframe!')
display(df.head())