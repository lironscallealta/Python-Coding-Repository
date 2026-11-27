student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
#replicate these two functions
print(f"sum fuction: {sum(student_scores)}") #sum
print(f"max function: {max(student_scores)}") #max

sum = 0
for score in student_scores:
    sum += score
print(f"manually sum: {sum}")

max = student_scores[0]

for i in range(len(student_scores) - 1):
    if student_scores[i] > max:
        max = student_scores[i]

print(f"manually max: {max}")

max2 = student_scores[0]
for score in student_scores:
    if score > max2:
        max2 = score

print(f"manually max: {max2}")
