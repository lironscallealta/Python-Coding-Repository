"""
Leap Year Rules:

- A year divisible by 4 is a leap year.
- Exception: a year divisible by 100 is not a leap year.
- Exception to that exception: a year divisible by 400 is a leap year.

Examples:
- 2024 is divisible by 4, but not by 100: leap year.
- 1900 is divisible by 100, but not by 400: not a leap year.
- 2000 is divisible by 400: leap year.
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

assert is_leap_year(2000) is True
assert is_leap_year(2020) is True
assert is_leap_year(2024) is True
assert is_leap_year(2400) is True
assert is_leap_year(1700) is False
assert is_leap_year(1989) is False
assert is_leap_year(2100) is False

print("All 7 tests passed!")