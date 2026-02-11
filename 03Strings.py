########################## Cadenas o Strings #################################

string_salto = "Éste es un STRING con salto \n de línea"
print(string_salto)
string_tab = "\t Este es un STRING con tabulación"
print(string_tab)
string_escaped = "\\tEste es un string con Scape o \\n Escaped"
print(string_escaped)

############################### Formateo #################################
name, surname, age = "Zoe", "Lynne", 30

print("Mi nombre es {} {} y mi edad es {}".format(name, surname, age))
print("Mi nombre es %s %s y mi edad es %d" %(name, surname, age))
print(f"Mi nombre es {name} {surname} y mi edad es {age}")

########################## Desempaquetado de caracteres ############################
language = "Python"
a,b,c,d,e,f = language
print(a)
print(b)

########################## División ############################

language_slice = language[1:4]
print(language_slice)