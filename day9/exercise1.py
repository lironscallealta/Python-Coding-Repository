"""
Functions with Outputs

Functions can have:
- A body that performs an action.
- Inputs that allow the function to work with different values.
- An output returned with the return statement.

PAUSE 1:
Create a function called format_name() that takes two inputs:
f_name and l_name.

"""
def format_name(f_name: str, l_name: str) -> str:
    name = [f_name, l_name]
    format = []

    for i in name:          
        formatting = i.title()       
        format.append(formatting)     
        
    format_name = format[0]
    format_surname = format[1]

    return format_name + " " + format_surname

print(format_name(f_name="jola", l_name= "buenas"))





"""
PAUSE 2:
Use the title() method to convert f_name and l_name to Title Case.

Function syntax:

def function_name(input_parameter):
    # Function body that uses the input
    return output

Print vs. Return:
The return statement sends a value back from a function so it can be
used later in the program. The print() function displays a value in
the console, but does not send that value back to the caller.
"""