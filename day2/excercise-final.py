"""We're going to build a tip calculator.
If the bill was $150.00, split between 5 people, with 12% tip.
Each person should pay:
After formatting the result to 2 decimal places = 33.60
"""

bill_amount = int(input("How much is the bill?\n"))
while bill_amount <= 9 or bill_amount >= 499:
    bill_amount = int(input("Bill amount have to be between 10 and 500\nTry again:\n"))

tip_amount = int(input("How much tip would you like to give? 10, 12, or 15?\n"))
while tip_amount not in [10, 12, 15]:
    tip_amount = int(input("How much tip would you like to give? 10, 12, or 15?\n"))


people = int(input("How many people to split the bill?\n"))
while (people < 0 or people > 15):
    people = int(input("should be a maximum of 10 people?\n"))

result = bill_amount * (1 + tip_amount/100) / people
print(f"Everyone should pay is: ${round(result,2)}")