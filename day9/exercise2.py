"""
Leap Year Challenge

Goal:
Write a program that returns True or False to indicate whether a given
year is a leap year.

A normal year has 365 days. A leap year has 366 days, with an extra day
in February.

Rules:
- A year is a leap year if it is divisible by 4 with no remainder.
- However, a year divisible by 100 with no remainder is not a leap year.
- Unless it is also divisible by 400 with no remainder; then it is a leap year.

Example: The year 2000 is a leap year.
1. 2000 is divisible by 4.
2. 2000 is divisible by 100, so it would not normally be a leap year.
3. 2000 is also divisible by 400, so it is a leap year.

Example: The year 2100 is not a leap year.
1. 2100 is divisible by 4.
2. 2100 is divisible by 100, so it would not normally be a leap year.
3. 2100 is not divisible by 400, so it is not a leap year.

The return value must be a boolean: True or False.

Example input: 2400
Example return: True

Example input: 1989
Example return: False
"""

def is_leap_year(year):
   
    if year % 100 == 0:
        if year % 400 == 0:
            return True
        return False
    
    elif year % 4 == 0:
        return True #leap  
    
    else:
        return False
