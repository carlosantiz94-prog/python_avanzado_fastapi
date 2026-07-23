# Sección 2 - LAB: literales de cadenas
# Aquí pruebo las distintas formas de escribir texto en Python

# comillas simples y dobles funcionan igual
frase1 = 'Aprendiendo Python'
frase2 = "Aprendiendo Python"
print(frase1 == frase2)

# con comillas triples puedo escribir varias líneas
mensaje = """Este mensaje
ocupa varias líneas
sin usar \\n"""
print(mensaje)

# caracteres especiales
print("Primera línea\nSegunda línea")   # \n hace un salto de línea
print("Ella dijo: \"hola\"")             # \" para poner comillas dentro de comillas

# cadena "cruda" (raw), útil por ejemplo para rutas de archivos
ruta = r"C:\Usuarios\estudiante\Documentos"
print(ruta)

# concatenar y repetir cadenas
saludo = "Hola" + " " + "Mundo"
print(saludo)
print("-" * 15)
print("La palabra tiene", len(saludo), "caracteres")
