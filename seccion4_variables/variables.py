# Sección 4 - LAB: variables

nombre = "Carlos"
edad = 30
altura = 1.75
es_estudiante = True

print(nombre, edad, altura, es_estudiante)

# en Python una variable puede cambiar de tipo sin problema
dato = 10
print(dato, type(dato))
dato = "ahora soy texto"
print(dato, type(dato))

# se pueden asignar varias variables en una sola línea
x, y, z = 1, 2, 3
print(x, y, z)

# intercambiar el valor de dos variables (swap)
a, b = 5, 10
print("antes:", a, b)
a, b = b, a
print("después:", a, b)
