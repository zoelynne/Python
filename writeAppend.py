lineas=["Esta es la linea A\n","Esta es la linea B\n","Esta es la linea C\n"]
with open('archivoEjemplo','a+') as archivo:
    for linea in lineas:
        print(linea)
        archivo.write(linea)