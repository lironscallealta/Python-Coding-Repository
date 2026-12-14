# DÍA 5: sumar puntajes y encontrar el mayor con ciclos for.
# Compara los resultados de Python con tus cálculos manuales.

student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
# 1. Funciones integradas: resultados de referencia.
print(f"Función sum: {sum(student_scores)}") #sum
print(f"Función max: {max(student_scores)}") #max

# 2. Acumulador: comenzar en cero y sumar cada puntaje.
sum_score = 0
for score in student_scores:
    sum_score += score
print(f"Suma manual: {sum_score}")

# 3. Máximo con índices: i representa una posición de la lista.
# Nota: range(len(student_scores) - 1) omite el último elemento.
# Se conserva el código original; el máximo sigue siendo 199 con estos datos.
max_score = 0

for i in range(len(student_scores) - 1):
    if student_scores[i] > max_score:
        max_score = student_scores[i]

print(f"Máximo manual: {max_score}")

# 4. Máximo usando valores: este ciclo recorre toda la lista.
# Ambos máximos comienzan en cero; estos ejemplos usan puntajes positivos.
max_score2 = 0
for score in student_scores:
    if score > max_score2:
        max_score2 = score

print(f"Máximo manual: {max_score2}")
