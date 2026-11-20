"""
Intercambio de variables.

Tenemos dos variables: vaso1 y vaso2.
vaso1 contiene leche y vaso2 contiene jugo.
Escribir tres líneas de código para intercambiar sus contenidos.
No se permite escribir las palabras "leche" ni "jugo" en la solución.
Solo se pueden usar variables para resolver el ejercicio.
"""

vaso1 = "leche"
vaso2 = "jugo"

# Mi solución: guardar un contenido antes de sobrescribirlo.
vaso3 = vaso1  # Conservar la leche en una variable temporal.
vaso1 = vaso2  # El primer vaso ahora contiene jugo.
vaso2 = vaso3  # Recuperar la leche para el segundo vaso.
