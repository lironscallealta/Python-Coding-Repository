student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}
 
# Crea un diccionario vacío para guardar los nuevos valores.
student_grades = {}
grade = ""
 
for names in student_scores:

    score = student_scores[names]

    if 91 <= score <= 100:
        grade = "Sobresaliente"
    elif 81 <= score <= 90:
        grade = "Supera las expectativas"
    elif 71 <= score <= 80:
        grade = "Aceptable"
    else:
        grade = "Reprobado"

    print(f"Estudiante: {names}.\n          --Evaluación: {grade}--")

    student_grades[names] = grade

print(f"Todos los resultados:\n{student_grades}")