# DAY 5: practice range(), accumulators, and conditions.

# 1. GAUSS CHALLENGE: add the numbers from 1 through 100.
# range(1, 101) includes 1 and stops before 101.
'''
Work out the total of the numbers between 1 and 100, inclusive of both 1 and 100.
'''
total = 0
for i in range(1, 101):
    total += i
print(total)

# 2. FIZZBUZZ: loop through the numbers and decide what to print.
# The % operator returns the remainder: zero means evenly divisible.
'''
FizzBuzz
You are going to write a program that automatically prints the solution to the FizzBuzz game. These are the rules of the FizzBuzz game:
Your program should print each number from 1 to 100 in turn and include number 100.
But when the number is divisible by 3 then instead of printing the number it should print "Fizz".
When the number is divisible by 5, then instead of printing the number it should print "Buzz".`
And if the number is divisible by both 3 and 5 e.g. 15 then instead of the number it should print "FizzBuzz"
'''
# Check the case divisible by BOTH 3 and 5 first.
# This makes 15 print FizzBuzz instead of matching the Fizz branch.
for number in range(1, 101):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")

    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)
