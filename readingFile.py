"""with open('archivoEjemplo','r') as archivo:
    contenido = archivo.read()
    print(contenido)

with open('archivoEjemplo','r') as archivo:
    contenido = archivo.readlines()
    print(contenido)

with open('archivoEjemplo','r') as archivo:
    contenido = archivo.readline()
    print(contenido)
"""
with open('archivoEjemplo','a+') as archivo:
    #archivo.seek(0)
    archivo.write("\n Esta es la linea M")
    archivo.seek(0)
    contenido = archivo.read()
    print(contenido)
    