# Sección 4 - LAB: un convertidor simple
# Convierto grados Celsius a Fahrenheit

celsius = 28
fahrenheit = celsius * 9 / 5 + 32

print(f"{celsius} grados Celsius son {fahrenheit} grados Fahrenheit")

# también aproveché para hacer uno de minutos a horas
minutos = 135
horas = minutos // 60
minutos_restantes = minutos % 60

print(f"{minutos} minutos son {horas} hora(s) con {minutos_restantes} minuto(s)")
