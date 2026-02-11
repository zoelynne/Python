def cleanFiles(act_mem, inact_mem):
    # TODO: Open the currentMem file as in r+ mode
    with open(act_mem,"r") as readfile:
        lineas=readfile.readlines()
        #TODO: Open the exMem file in a+ mode
        #Separar encabezado y datos:
    encabezado=lineas[0]
    contenido=lineas[1:]
    #Filtraremos los miembros activos e inactivos:
    activos=[]
    inactivos=[]
   #TODO: Read each member in the currentMem (1 member per row) file into a list.
    for linea in contenido:
        if 'no' in linea:
            inactivos.append(linea)
        elif 'yes' in linea:
            activos.append(linea)
        else:
            print(f"Advertencia: Línea sin 'yes' o 'no': {linea.strip()}")
    #Escribir en el archivo de miembros activos:
    with open(act_mem,'w') as writefile:
        writefile.writelines(encabezado)
        writefile.writelines(activos)
    #Leer miembros inactivos y agregar si hay nuevos
    with open(inact_mem,'r') as readfile:
        existentes=readfile.readlines()
    with open(inact_mem,'a') as writefile:
        writefile.writelines(inactivos)
        print("nuevo archivo de inactivos")
        
        
        # Hint: Recall that the first line in the file is the header.

        #TODO: iterate through the members and create a new list of the innactive members

        # Go to the beginning of the currentMem file
        # TODO: Iterate through the members list. 
        # If a member is inactive, add them to exMem, otherwise write them into currentMem

        
    
    #pass # Remove this line when done implementation


# The code below is to help you view the files.
# Do not modify this code for this exercise.
act_mem = 'members.txt'
inact_mem = 'inactive.txt'
cleanFiles(act_mem,inact_mem)


headers = "Membership No  Date Joined  Active  \n"
with open(act_mem,'r') as readFile:
    print("Active Members: \n\n")
    print(readFile.read())
    
with open(inact_mem,'r') as readFile:
    print("Inactive Members: \n\n")
    print(readFile.read())