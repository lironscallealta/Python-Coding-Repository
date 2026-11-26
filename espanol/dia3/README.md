# Día 3 · Condicionales y operadores lógicos

Versión en español de los ejercicios de [Day 3](../../day3/README.md).
Los ejemplos traducen los nombres de variables y funciones, los mensajes y las explicaciones.

[La Isla del Tesoro](proyectos/isla_del_tesoro/proyecto_final.py) es una aventura de terminal en la que tus decisiones determinan si encuentras el tesoro. Usa `match` para seleccionar cada etapa y condicionales para evaluar tus decisiones.

## Archivos de práctica

- [operacion.py](practica/operacion.py): usa el operador de resto para comprobar si un número es par o impar.
- [ejercicio.py](ejercicios/ejercicio.py): usa `if`, `elif` y `else` para clasificar un valor de IMC.
- [operadores_logicos.py](practica/operadores_logicos.py): calcula el precio de una entrada a la montaña rusa según la altura y la edad.
- [ejercicio_pizza.py](ejercicios/ejercicio_pizza.py): calcula el precio de un pedido de pizza según el tamaño y los ingredientes adicionales.

## Ejecución

Desde la raíz del repositorio, con Python 3.10 o posterior:

```console
python espanol/dia3/proyectos/isla_del_tesoro/proyecto_final.py
```

En Windows también se puede usar `py -3` en lugar de `python`.

## Respuestas en español

- En la Isla del Tesoro, escribe `izquierda` o `derecha`, luego `esperar` o `nadar` y finalmente `roja`, `amarilla` o `azul`.
- En el pedido de pizza, elige `P` (pequeña), `M` (mediana) o `G` (grande); responde `S` o `N` para el pepperoni y el queso extra.
- En la montaña rusa, responde `S` si quieres una foto. La entrada es gratis entre los 45 y los 55 años inclusive; la foto sigue costando $3.

Se conserva la lógica de los ejercicios originales. Las entradas numéricas se convierten con `int()`: escribir texto o decimales produce un `ValueError`.

[Volver al índice del repositorio](../../README.md)
