for i in range(1, 15):
    if i < 13 and i % 3 != 0:  # Menor a 13 Y NO múltiplo de 3
        print(i)

print("Números del 1 al 14 que son menores a 13 y NO múltiplos de 3:")
for i in range(1, 15):
    if i < 13:           # Primero verificamos que sea menor a 13
        if i % 3 != 0:   # Luego verificamos que NO sea múltiplo de 3
            print(i)

