import requests
import pandas as pd
import io

URL = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/Canada.xlsx'
#Guardar todo el contenido de la URL en una variable 
response = requests.get(URL)
#Convertir el contenido de la URL a bytes y almacenarlo en memoria sin descargar el archivo
file_bytes=io.BytesIO(response.content)
#Leer el archivo excel con pandas

df = pd.read_excel(file_bytes,
    sheet_name='Canada by Citizenship',
    skiprows=range(20),
    skipfooter=2
)
print('Data downloaded and read into a dataframe!')
print(df.head())
print('Tail!')
print(df.tail())
print('Info!')
print(df.info(verbose=False))
print('Shape!')
print(df.shape)
print('Columns!')
print(df.columns)
print('Index!')
print(df.index)
print('Describe!')
print(df.describe())
print("\n Convertir a lista") #Los numero se convierten en strings, pero aquí no funcionó
print(df.columns.tolist())
#Axis 0 es filas, Axis 1 es columnas
df.drop(['AREA','REG','Type','Coverage'], axis=1, inplace=True)
print('New Shape!')
print(df.shape)
print(df.head(2))

print('\n Renombrar columnas')
df.rename(columns={'OdName':'Country', 'AreaName':'Continent', 'RegName':'Region'}, inplace=True)

# Convertir todos los nombres de columnas a string para evitar KeyError con los años
df.columns = list(map(str, df.columns))

#print('\n Establecer "Country" como índice')
#df.set_index('Country', inplace=True)

print(df.head(2))

print('\n Agregar columna Total')
# Ahora que las columnas son strings, podemos usar slicing con strings
df['Total'] = df.loc[:, '1980':'2013'].sum(axis=1)
print(df['Total'].head())
#Encontrar campos nulos
print(df.isnull().sum())
print("Serie de columnas")
print(df.Country.count())#Funciona como un filtro cuando no hay espacios en el nombre de la columna
print(df['Country'].head())#Funciona como un filtro cuando hay espacios en el nombre de la columna
print(df[['Country','Continent','Region']].head())#Retorna un dataframe con las columnas especificadas
print("\n Filtrar filas")
print(df[df['Country']=='India'])
#Nuevo dataframe con datos de pais y años
print("\n Nuevo dataframe con datos de pais y años")
new_df = df[['Country', '1980', '1981', '1982', '1983', '1984', '1985']]
print(new_df.head())
new_df.set_index('Country', inplace=True)#The opposite of set is reset. So to reset the index, we can use df_can.reset_index()
print(new_df.head(3))
#new_df.index.name = None
print(new_df.head(3))
print("\n Ordenar")
#new_df = new_df.sort_values(by='Continent', ascending=True)
#print(new_df.head(6))
print(new_df.loc['India'])
print(new_df.loc['India', '1980'])
#iloc es para seleccionar filas y columnas por su posición
print("\n Iloc")
print(df.iloc[90])
df_slice = df.iloc[90:100]
print(df_slice.head())
#With index
print("\n With index")
print(new_df[new_df.index == 'India'])
years=list(map(str, range(1980, 2014)))
print(years)
#Try convert to strings again
new_df.columns = list(map(str, new_df.columns))

print("\n Columnas")
print(df.columns)
print("\n Indices")
print(df.index)
#Filtrando por múltiples Criterios
print("\n Filtrando por múltiples Criterios")
print(df[(df['Continent']=='Asia') & (df['Region']=='Southern Asia')])