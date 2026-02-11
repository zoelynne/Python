"""
PlayListRatings = [10, 9.5, 10, 8, 7.5, 5, 10, 10]
rate=0
while (rate<len(PlayListRatings) and PlayListRatings[rate]>=6):
    print(PlayListRatings[rate])
    rate+=1

PlayListRatings = [10, 9.5, 10, 8, 7.5, 5, 10, 10]
i = 0
Rating = PlayListRatings[0]
while(i < len(PlayListRatings) and Rating >= 6):
    print(Rating)
    i = i + 1 # This prints the value 10 only once 
    Rating = PlayListRatings[i]
    #i = i + 1
"""
PlayListRatings = [10, 9.5, 10, 8, 7.5, 5, 10, 10]
i = 0

while i < len(PlayListRatings):
    if PlayListRatings[i] >= 6:
        print(PlayListRatings[i])
        i += 1
    else:
        break

-----------------------------------------------------------
squares = ['orange', 'orange', 'purple', 'blue', 'orange']
new_squares = []
color=0
while color <len(squares):
    if squares[color]=='orange':
        print(squares[color])
        new_squares.append(squares[color])
        color+=1
    else:
        color +=1
        continue
print(f"Lista original: {squares}")
print(f"\n Lista filtrada: {new_squares}")

# Ideas con IA

squares = ['orange', 'orange', 'purple', 'blue', 'orange']
new_squares = []
color = 0

while color < len(squares):
    if squares[color] == 'orange':
        print(squares[color])
        new_squares.append(squares[color])
    color += 1  # Incrementar siempre, sin importar el if/else

print(f"Lista original: {squares}")
print(f"\nLista filtrada: {new_squares}")

squares = ['orange', 'orange', 'purple', 'blue ', 'orange']
new_squares = []

i = 0
while i < len(squares):
    # Limpia espacios y convierte a minúsculas para comparar
    elemento_limpio = squares[i].strip().lower()
    
    if elemento_limpio == 'orange':
        print(f"Elemento {i}: '{squares[i]}' es orange")
        new_squares.append(squares[i].strip())  # Guardamos limpio
    
    i += 1  # Incrementar siempre para avanzar

print(f"\nResultado final: {new_squares}")

squares = ['orange', 'orange', 'purple', 'blue ', 'orange']

# Filtrar solo los 'orange' (limpiando espacios)
new_squares = [color.strip() for color in squares if color.strip().lower() == 'orange']

print("Original:", squares)
print("Filtrada:", new_squares)


