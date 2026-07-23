# Fundamentos de Python — Variables, Operadores y Cadenas

Este es mi proyecto para la actividad **GA1-220501093-04-AA1-EV01**. Reúne
los ejercicios y laboratorios de las secciones 1 a 4 de la guía: `print()`,
literales de cadenas, operadores matemáticos y variables.

## Cómo está organizado

```
fundamentos_python/
├── seccion1_hola_mundo/     -> los laboratorios de print()
├── seccion2_literales/      -> literales de cadenas
├── seccion3_operadores/     -> ejercicios de operadores matemáticos
├── seccion4_variables/      -> variables y expresiones
└── src/
    └── puntaje_final_jugador.py   -> un programa que junta todo lo anterior
```

## Cómo correr los scripts

Solo se necesita Python 3 instalado. Desde la carpeta del proyecto:

```bash
python3 seccion1_hola_mundo/print_basico.py
python3 seccion3_operadores/operadores_matematicos.py
python3 src/puntaje_final_jugador.py
```

## Los ejercicios de operadores matemáticos

Para practicar los operadores se me ocurrió un ejemplo sencillo: voy a
una tienda con un presupuesto de $30.000 y quiero comprar 7 unidades de
un producto que cuesta $4.500 cada una. Con esos tres datos resolví lo
siguiente:

- **Suma (`+`)**: el total de la compra más un domicilio fijo de $3.000.
- **Resta (`-`)**: cuánto dinero me queda del presupuesto.
- **Multiplicación (`*`)**: el costo total (precio x cantidad).
- **División (`/`)**: cuántas unidades alcanzaría a pagar (con decimales).
- **División entera (`//`)**: cuántas unidades *completas* puedo comprar.
- **Módulo (`%`)**: cuánto dinero me sobra después de comprar esas unidades completas.
- **Potencia (`**`)**: de paso calculé el área de un terreno cuadrado, como ejemplo aparte.
- **Comparaciones (`>=`, `==`, `!=`)**: para saber si el presupuesto alcanza.
- **Operador lógico (`and`)**: para validar si la compra se puede hacer o no.

Con estos números, la compra completa cuesta $31.500 y el presupuesto es de
$30.000, así que **no alcanza** — por eso el resultado de las comparaciones
da `False`. Me pareció un buen ejemplo porque no siempre el resultado
"esperado" es que sí alcance; ayuda a entender que las comparaciones
devuelven lo que es verdad, no lo que uno quisiera.

Al correr el script se ve algo así:

```
--- Ejercicios de operadores ---
Total con domicilio: 34500
Dinero restante: -1500
Costo total de la compra: 31500
Unidades que alcanzo a pagar: 6.67
Unidades completas: 6
Dinero sobrante: 3000
Área del terreno: 25

--- Comparaciones ---
¿Me alcanza el presupuesto? False
¿El total es igual al presupuesto? False
¿La cantidad es distinta de 0? True

--- Ejemplo con operador lógico ---
¿La compra se puede hacer? False
```

## El programa que junta todo

En `src/puntaje_final_jugador.py` hice un ejemplo un poco más largo donde
uso variables, operadores y `print()` juntos: calculo el puntaje final de
un jugador de un videojuego (puntos base + monedas + nivel - derrotas) y
según el resultado le asigno una categoría (Oro, Plata o Bronce).

## Lo que aprendí haciendo esto

- `/` siempre da un número decimal, mientras que `//` descarta los
  decimales — al principio los confundía.
- `%` no es un porcentaje, es el residuo de una división. Me sirvió mucho
  para calcular "lo que sobra" después de dividir.
- El orden en que Python resuelve las operaciones es el mismo que en
  matemáticas: primero potencias, luego multiplicación/división y al
  final suma/resta. Si quiero cambiar ese orden, uso paréntesis.
- Los f-strings (`f"..."`) hacen mucho más fácil meter variables dentro
  de un texto, comparado con ir concatenando con `+`.
