numeroUno=input('Ingrese el primer Número: ')
numeroUno=float(numeroUno)
porcentaje=0.18
#numeroDos=input('Ingrese el segundo número:')
#numeroDos=int(numeroDos)
impuesto=numeroUno*porcentaje
#resultado=numeroUno+(numeroUno*porcentaje)
print('El impuesto al producto es: ',impuesto)
numeroUno+=impuesto
print('El precio total con impuesto es: ',numeroUno)