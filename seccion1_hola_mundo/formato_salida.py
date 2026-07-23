# Sección 1 - LAB: dando formato a la salida
# Diferentes formas de mostrar variables dentro de un texto

nombre = "juan camilo sarrazola" 
edad = 37
promedio = 8.6789

# f-strings, es la forma que más uso porque es más fácil de leer
print(f"Hola, soy {nombre} y tengo {edad} años")
print(f"Mi promedio es {promedio:.2f}")

# con .format(), la forma "clásica"
print("Hola, soy {} y tengo {} años".format(nombre, edad))

# con % , una forma más antigua pero que también se ve en varios lados
print("Hola, soy %s y tengo %d años" % (nombre, edad))
