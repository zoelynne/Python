def complex_task(num):
    try:
        difference=num-5
        result=num/difference
        return result
    except Exception as e:
        print(f"Algo salió mal {e}")
try:
    numero=float(input("Ingresa un número: "))
    print(complex_task(numero))
except ValueError:
    print("Error, numero no valido")

num=input("Ingresa un número: ")
print(complex_task(num))