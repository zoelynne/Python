montoConsumo=float(input('Ingresa el monto total del consumo:  '))

if montoConsumo <= 50:
    print('No aplica descuento, usted paga: ',montoConsumo)
elif montoConsumo >50 and montoConsumo <=100:
    descuento=montoConsumo*0.10
    montoConsumo=montoConsumo-descuento
    print('Aplica descuento del 10%',descuento,'por lo que usted paga sólo: ',montoConsumo)
elif montoConsumo > 100 and montoConsumo <=200:
    descuento=montoConsumo*0.2
    montoConsumo=montoConsumo-descuento
    print('Aplica descuento del 20%, por lo que usted paga: ', montoConsumo)
elif montoConsumo >200:
    descuento=montoConsumo*0.3
    montoConsumo=montoConsumo-descuento
    print('Aplica descuento del 30%, por lo que usted paga: ', montoConsumo)