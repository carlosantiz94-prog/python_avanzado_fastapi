# Sección 3 - Ejercicios de operadores matemáticos
#
# Ejercicio: voy a la tienda a comprar un producto y quiero ver
# cuánto gasto, cuánto me sobra y si me alcanza el presupuesto.

precio_unitario = 4500
cantidad = 7
presupuesto = 30000

print("--- Ejercicios de operadores ---")

# suma: cuánto pago en total si le agrego el domicilio
total_con_domicilio = precio_unitario * cantidad + 3000
print("Total con domicilio:", total_con_domicilio)

# resta: cuánto me queda del presupuesto
total_compra = precio_unitario * cantidad
dinero_restante = presupuesto - total_compra
print("Dinero restante:", dinero_restante)

# multiplicación: cuánto cuesta la compra completa
print("Costo total de la compra:", total_compra)

# división: cuántas unidades podría pagar (con decimales)
print("Unidades que alcanzo a pagar:", round(presupuesto / precio_unitario, 2))

# división entera: cuántas unidades completas puedo comprar
print("Unidades completas:", presupuesto // precio_unitario)

# módulo: cuánto dinero me sobra después de comprar unidades completas
print("Dinero sobrante:", presupuesto % precio_unitario)

# potencia: área de un terreno cuadrado de lado 5
print("Área del terreno:", 5 ** 2)

print("\n--- Comparaciones ---")
print("¿Me alcanza el presupuesto?", presupuesto >= total_compra)
print("¿El total es igual al presupuesto?", total_compra == presupuesto)
print("¿La cantidad es distinta de 0?", cantidad != 0)

print("\n--- Ejemplo con operador lógico ---")
compra_valida = cantidad > 0 and presupuesto >= total_compra
print("¿La compra se puede hacer?", compra_valida)
