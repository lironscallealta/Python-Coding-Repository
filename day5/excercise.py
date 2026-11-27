student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
#replicate these two functions
print(f"sum fuction: {sum(student_scores)}") #sum
print(f"max function: {max(student_scores)}") #max

sum_score = 0
for score in student_scores:
    sum_score += score
print(f"manually sum: {sum_score}")

max_score = 0

for i in range(len(student_scores) - 1):
    if student_scores[i] > max_score:
        max_score = student_scores[i]

print(f"manually max: {max_score}")

max_score2 = 0
for score in student_scores:
    if score > max_score2:
        max_score2 = score

print(f"manually max: {max_score2}")
