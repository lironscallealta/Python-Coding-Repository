'''
Example: Higher-Order Function in Python
A higher-order function is a function that takes another function as an argument 
or returns a function as a result. In this example, calculator() receives 
another function (such as add, subtract, multiply, or divide) via the 'func' 
parameter and executes it using n1 and n2.
'''

"""Higher orden Function"""

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

def calculator(n1, n2, func):
    return func(n1, n2)

result = calculator(2, 3, add)
print(result)
