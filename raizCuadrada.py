import math
def square_root(number):
    try:
        result=math.sqrt(number)
        return result
    except ValueError:
        print("Error: No es un numero válido")
try:
    number=float(input("Ingresa un numero válido: "))
    print(f"La raiz cuadrada de {number} es {square_root(number)}")
except ValueError:
    print("Error: No es un numero válido")