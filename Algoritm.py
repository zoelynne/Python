#Se utiliza la biblioteca re para la importación y manejo de archivos en Python
#import re
#Lista de direcciones IP a eliminar
listaEliminar=["192.168.6.9", "192.168.52.90", "192.168.90.124"]
#Importar archivo con direcciones IP
archivoImportado="D:\zoely\Documentos\Cursos Enrolados\Google Cybersecurity Professional - Coursera\Curso 7 - Automatiza Tareas con Python\direccionesIP.txt"
#Abrir el archivo
with open(archivoImportado,"r") as Archivo:
    direccionesIP=Archivo.read()
print(direccionesIP)

#Dividir el archivo para convertir los datos a una lista
direccionesIP=direccionesIP.split()

#Ciclo for para ir eliminando las coincidencias de la lista a eliminar con el métido remove().
for elemento in listaEliminar:
    direccionesIP.remove(elemento)
print(direccionesIP)

#Regresar el archivo a formato cadena
direccionesIP="".join(direccionesIP)

#Escribir los cambios en el archivo
with open(archivoImportado,"w") as archivoActualizado:
    archivoActualizado.write(direccionesIP)
#Volver a leer el archivo actualizado
with open(archivoImportado,"r") as nuevoArchivo:
    resultadoFinal=nuevoArchivo.read()
#Imprimir resultado de haber eliminado elementos y convertir nuevamente a cadena los archivos de archivoImportado
print(resultadoFinal)