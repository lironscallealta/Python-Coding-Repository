# DAY 5: sum scores and find the highest score using for loops.
# Compare Python's results with your manual implementations.

student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
# 1. Built-in functions: reference results.
print(f"sum fuction: {sum(student_scores)}") #sum
print(f"max function: {max(student_scores)}") #max

# 2. Accumulator: start at zero and add each score.
sum_score = 0
for score in student_scores:
    sum_score += score
print(f"manually sum: {sum_score}")

# 3. Maximum using indices: i represents a position in the list.
# Note: range(len(student_scores) - 1) skips the last element.
# The original code is preserved; the maximum is still 199 for this data.
max_score = 0

for i in range(len(student_scores) - 1):
    if student_scores[i] > max_score:
        max_score = student_scores[i]

print(f"manually max: {max_score}")

# 4. Maximum using values: this loop visits the entire list.
# Both maximum values start at zero; these examples use positive scores.
max_score2 = 0
for score in student_scores:
    if score > max_score2:
        max_score2 = score

print(f"manually max: {max_score2}")
