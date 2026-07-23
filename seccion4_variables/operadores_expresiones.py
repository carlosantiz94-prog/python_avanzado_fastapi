# Sección 4 - LAB: operadores y expresiones

base = 8
altura = 5

# área de un triángulo
area = (base * altura) / 2
print("Área del triángulo:", area)

# la multiplicación se resuelve antes que la suma
print("10 + 2 * 5 =", 10 + 2 * 5)
print("(10 + 2) * 5 =", (10 + 2) * 5)

# precio con descuento
precio = 120000
descuento = 15
precio_final = precio - (precio * descuento / 100)
print("Precio con descuento:", precio_final)

# expresión booleana
edad = 20
tiene_carnet = True
puede_conducir = edad >= 18 and tiene_carnet
print("¿Puede conducir?", puede_conducir)
