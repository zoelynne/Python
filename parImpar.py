#Entrada de Datos
numero=int(input("Ingrese un número entero: "))

"""if numero%2 == 0:
    print("Es Par")
else:
    print("Es Impar")"""

if numero>0:
    print("Es un número par positivo" if numero%2==0 else "Es impar positivo")
elif numero<0:
    print("Es un número par negativo" if numero%2 ==0 else "Es impar negativo")
else:
    print("El número es cero")