
student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}
 
# Create an empty dictionary to collect the new values.
student_grades = {}
grade = ""
 
for names in student_scores:

    score = student_scores[names]

    if 91 <= score <= 100:
        grade = "Outstanding"
    elif 81 <= score <= 90:
        grade = "Exceeds Expectations"
    elif 71 <= score <= 80:
        grade = "Acceptable"
    else:
        grade = "Fail"
    print(f"Student: {names}.\n          --Calification Quality: {grade}--")

    student_grades[names] = grade

print(f"All results:\n{student_grades}")