import matplotlib.pyplot as plt
import pandas as pd
import pylab as pl
import numpy as np

url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-ML0101EN-SkillsNetwork/labs/Module%202/data/FuelConsumptionCo2.csv"

df = pd.read_csv(url)
print(df.head())
print(df.describe())

cdf= df[['ENGINESIZE','CYLINDERS','FUELCONSUMPTION_CITY','FUELCONSUMPTION_HWY','FUELCONSUMPTION_COMB','CO2EMISSIONS']]
print(cdf.head())

plt.scatter(cdf.ENGINESIZE,cdf.CO2EMISSIONS,color='m')
plt.xlabel("Tamaño del Motor")
plt.ylabel("Emisiones de CO2")
plt.show()

"""msk = np.random.rand(len(df)) < 0.8
train = cdf[msk]
test = cdf[~msk]"""
