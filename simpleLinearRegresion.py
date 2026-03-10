import matplotlib_inline.backend_inline
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import pylab as pl
from sklearn import linear_model
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
#%matplotlib inline

#Descargar el Dataset
url="https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-ML0101EN-SkillsNetwork/labs/Module%202/data/FuelConsumptionCo2.csv"
df=pd.read_csv(url)
print(df.head())
print(df.describe())
cdf=df[['ENGINESIZE','CYLINDERS','FUELCONSUMPTION_COMB','CO2EMISSIONS']]
print(cdf.head(9))
#plt.scatter(cdf.ENGINESIZE, cdf.CO2EMISSIONS, color='blue')
#plt.xlabel("Engine size")
#plt.ylabel("Emission")
#plt.show()
#PLOTTING
"""Viz = cdf[['ENGINESIZE','CYLINDERS','FUELCONSUMPTION_COMB','CO2EMISSIONS']]
Viz.hist()
plt.show()
"""
plt.scatter(cdf.CYLINDERS,cdf.CO2EMISSIONS,color='red')
plt.xlabel("Cylinders")
plt.ylabel("Emission")
plt.show()

msk=np.random.rand(len(df))<0.8
train=cdf[msk]
test=cdf[~msk]

"""plt.scatter(train.ENGINESIZE, train.CO2EMISSIONS, color="magenta")
plt.colorbar()
plt.xlabel("Engine size")
plt.ylabel("Emission")
plt.show()"""

regr=linear_model.LinearRegression()
train_x=np.asanyarray(train[['ENGINESIZE']])
train_y=np.asanyarray(train[['CO2EMISSIONS']])
regr.fit(train_x,train_y)
print('Coefficient: ',regr.coef_)
print('Intercept: ',regr.intercept_)

plt.scatter(train.ENGINESIZE, train.CO2EMISSIONS,  color='blue')
plt.plot(train_x, regr.coef_[0][0]*train_x + regr.intercept_[0], '-r')
plt.xlabel("Engine size")
plt.ylabel("Emission")
plt.show()

#Testing the Model
test_x=np.asanyarray(test[['ENGINESIZE']])
test_y=np.asanyarray(test[['CO2EMISSIONS']])
test_y_ = regr.predict(test_x)

print("Mean absolute error: %.2f" % np.mean(np.absolute(test_y_ - test_y)))
print("Residual sum of squares (MSE): %.2f" % np.mean((test_y_ - test_y) ** 2))
print("R2-score: %.2f" % r2_score(test_y_ , test_y))

#Evaluating the model

train_x = train[['FUELCONSUMPTION_COMB']]
test_x = test[['FUELCONSUMPTION_COMB']]

regr = linear_model.LinearRegression()
regr.fit(train_x, train_y)

print('Coefficient: ', regr.coef_)
print('Intercept: ', regr.intercept_)

predictions = regr.predict(test_x)

print("Mean absolute error predicted: %.2f" % np.mean(np.absolute(predictions - test_y)))
print("Residual sum of squares (MSE) predicted: %.2f" % np.mean((predictions - test_y) ** 2))
print("R2-score predicted: %.2f" % r2_score(predictions , test_y))

mae=np.mean(np.absolute(predictions -test_y))
print(f"MAE: {mae:.2f}")

mse=np.mean((predictions -test_y)**2)
print(f"MSE: {mse:.2f}")

r2=r2_score(predictions,test_y)
print(f"R2-score: {r2:.2f}")