# Día 2 · Tipos de datos y operaciones aritméticas

Versión en español de los ejercicios de [Day 2](../../day2/README.md).
Los ejemplos traducen los nombres de variables, los mensajes y las explicaciones.

## Archivos de práctica

- [principal.py](practica/principal.py): tipos `str`, `int`, `float` y `bool`, concatenación y conversión de tipos.
- [operaciones_basicas.py](practica/operaciones_basicas.py): operadores aritméticos y orden de las operaciones.
- [operaciones_matematicas.py](practica/operaciones_matematicas.py): suma, resta, multiplicación, división, división entera y potencias.
- [ejercicio.py](ejercicios/ejercicio.py): cálculo del índice de masa corporal (IMC), conversión a entero y redondeo.
- [proyecto_final.py](proyectos/calculadora_propinas/proyecto_final.py): calculadora para repartir una cuenta con propina entre varias personas.

## Ejecución

Desde la raíz del repositorio:

```console
python espanol/dia2/proyectos/calculadora_propinas/proyecto_final.py
```

En Windows también se puede usar `py -3` en lugar de `python`.

## Calculadora de propinas

Se ingresa una cuenta entera entre 10 y 500, una propina de 10, 12 o 15 por ciento y una cantidad de personas entre 1 y 15.
Por ejemplo, una cuenta de 150 con una propina del 12 % entre 5 personas da **33.60 por persona**.

En esta versión se ajustan los límites de la cuenta para que coincidan con el mensaje, se evita dividir entre cero y se muestra el resultado con dos decimales.
Como en el ejercicio original, las entradas se convierten con `int()`: escribir letras o números con decimales produce un `ValueError`.

[Volver al índice del repositorio](../../README.md)
