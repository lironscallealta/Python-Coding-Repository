"""
Prime Number Checker

A prime number is an integer greater than 1 that is divisible only by 1
and itself.

Write a function called is_prime() that takes a number and returns True
if it is prime, or False otherwise.

Examples:
- 7 is prime because it is divisible only by 1 and 7.
- 4 is not prime because it is also divisible by 2.
- 2 is prime.
- 1 is not prime.

Example inputs and expected results:
- is_prime(73) -> True
- is_prime(75) -> False
"""

def is_prime(num):
    if num != 1:
        if num % num == 0 and num % 1 == 0:
            for number in range(2, num):
                if num % number == 0:
                    return False
            return True    
    else:
        return False


assert is_prime(73) is True
assert is_prime(75) is False
assert is_prime(2) is True
assert is_prime(1) is False
assert is_prime(7) is True
assert is_prime(4) is False

print("All prime number tests passed!")


def is_prime_solution_2(num):
    if num == 2:
        return True
    if num == 1:
        return False
 
    # Loop through all the numbers between 2 and the number
    for i in range(2, num):
        # Check if the number (num) can be divided by the potential prime number
        if num % i == 0:
            return False
 
    # this return is outside the for loop which will only run once the loop finishes and none of the numbers are divisible. Therefore it is prime.
    return True