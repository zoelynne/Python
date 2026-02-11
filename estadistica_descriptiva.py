import pandas as panda

df=panda.DataFrame({"numeros": [1,2,3,4,5]})
df
print("Mediana: ", df.median())
print("Media: ", df.mean())
print("Moda: ", df.mode())
print("Varianza: ", df.var())
print("Desviacion estandar: ", df.std())