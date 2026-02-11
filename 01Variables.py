my_int_value = 10
my_bool_value = False
my_name = 'Zoe'
#Convertir una variable
my_int_to_string = str(my_int_value)

#Variables en una sola línea
nombre, apellido, alias, age = 'Zoe', 'Lynne', 'Wanderer', 30

print(type(my_int_to_string))
#Contactenación de valores
print('El tipo de variable convertida es ', my_int_to_string,'La variable booleana está en ', my_bool_value)

#Funciones del sistema
print(len(my_int_to_string)) #Contador de caracteres
print('Tu nombre tiene ésta cantidad de caracteres: ',len(my_name))
print('Mi nombre es: ',nombre, apellido, 'Mi alias es: ', alias, 'Mi edad es: ',age)

#Inputs
primer_nombre = input('¿Cuál es tu nombre? ')
age = input('Cuál es tu edad? ')

print('Tu nombre es : ',primer_nombre)
print('Tu edad es : ',age)

#Forzar tipado, no

address: str = "Mi casa está en"
address = 21
print(type(address))