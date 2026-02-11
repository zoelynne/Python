def self_divide(numerator,denominator):
    try:
        resultado=numerator/denominator
        return resultado
    except ZeroDivisionError:
        print("Error: Cannot divide by Zero")
        return None
    except ValueError:
        message="No ingresaste un número"
        print("You did not provide a number")
        return message
    except Exception as e:
        print(f"Something went wrong:{e}")
        return None
    else:
        print(f"success a= {resultado}")
    finally:
        print("Processing Complete")
try:
    numerator=int(input("Enter the numerator value:-"))
    denominator=int(input("Enter the denominator value:-"))
    print(self_divide(numerator,denominator))
except ValueError:
    print("Debes ingresar números válidos")