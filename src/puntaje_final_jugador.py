# Proyecto integrador: puntaje final de un jugador
#
# Junto todo lo que fui aprendiendo (print, cadenas, operadores y
# variables) en un solo ejemplo: calcular el puntaje final de un
# jugador de videojuego.

nombre_jugador = "Jugador1"
puntos_base = 1500
monedas = 87
nivel = 3
derrotas = 2

# cada moneda vale 10 puntos, cada nivel 500, cada derrota resta 200
puntaje_final = puntos_base + (monedas * 10) + (nivel * 500) - (derrotas * 200)

if puntaje_final >= 3000:
    categoria = "Oro"
elif puntaje_final >= 2000:
    categoria = "Plata"
else:
    categoria = "Bronce"

print("Reporte final de", nombre_jugador)
print("Puntos base:", puntos_base)
print("Monedas recolectadas:", monedas)
print("Nivel completado:", nivel)
print("Derrotas:", derrotas)
print("Puntaje final:", puntaje_final)
print("Categoría:", categoria)
