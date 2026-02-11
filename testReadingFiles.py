def readFiles():
    with open("members.txt","r+") as readFile:
        lineas=readFile.readlines()
        print(lineas)
    with open("inactive.txt","r+") as readFile:
        lineas=readFile.readlines()
        print(lineas)
    encabezado=lineas[0]
    contenido=lineas[1:]
    print(encabezado)
    print(contenido)
readFiles()