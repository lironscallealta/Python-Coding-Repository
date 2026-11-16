import random
import my_module
from my_another_module import list_numbers, playing

any_nymber = random.random()

print(round(any_nymber, 1) * 10)
print(random.randint(1, 100))
print(my_module.my_number)
print(f"{playing}-{list_numbers[1]}")

"""
Modules in Python
Python allows us to put code into different files 
and import that code if needed. This means that we can better
organise and modularise our code.

You can create a new module simply by creating a new .py file, and
then you can import variables or functions from that file just by using the import keyword.

Random Floats
You can generate a random number between 0.0 (inclusive) 
and 1.0 (not inclusive) using the following code from the random module:

"""

random_float = random.uniform(1, 10)
# This will generate a random floating point number between 1 and 10.
"""
This method may or may not include the upper bound 
depending on the rounding of the floating point number.
 So it's best represented as:
a <= random.uniform(a,b) <= b"""
print(random_float)
