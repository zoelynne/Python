import pandas as pd
import numpy as np

url='https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/Canada.xlsx'

df=pd.read_excel(url)
print(df.head())

print(df.info())

df_canada=pd.read_excel(
    url,
    sheet_name='Canada by Citizenship',
    skiprows=range(20),
    skipfooter=2
)
print(df_canada.head())
print(df_canada.tail())

print(df_canada.shape)
print(df_canada.info(verbose=False))
print(df_canada.columns)