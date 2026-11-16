"""
Python modules let you organize code across files and reuse it.
Use `import module` to access names through the module, or
`from module import name` to use a specific name directly.

random.random() returns a float in the range 0.0 <= x < 1.0.
Multiplying that result by 10 gives a float in the range 0.0 <= x < 10.0.
random.uniform(1, 10) returns a float between 1.0 and 10.0.
Whether it can return the upper bound depends on floating-point rounding.
random.randint(1, 100) returns an integer in the range 1 <= x <= 100.
"""

import random

import my_module
from my_another_module import list_numbers, playing

random_number = random.random()
random_integer = random.randint(1, 100)
random_float = random.uniform(1, 10)

print(f"This is a random float from 0.0 up to 10.0: {random_number * 10}")
print(f"This is a random integer from 1 to 100, inclusive: {random_integer}")
print(f"This is the value of my_number from my_module: {my_module.my_number}")
print(f"Playing: {playing}. Second number in list_numbers: {list_numbers[1]}")
print(f"This is a random float between 1.0 and 10.0: {random_float}")