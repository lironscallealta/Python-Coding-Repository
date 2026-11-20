# Starting
# Use what you learnt to print out the words "Hello world!" with Python code.
print("hello World")

# Learn to use string concatenation and the new line escape sequence to format strings in Python.
print("Hello World\nHello World")

# Add space between the strings
print("Hello" + " " + "My friend")

# earn to use the Python input() function to collect user input and use it within your code.
name = input("What is your name?:\n").strip()
if name.isdigit() == False:
    print("Your name is " + name.capitalize())
else:
    print("It can't be a number")

# without storage variables.
print(
    "Hello Mr. " + name + " " + input("And your surname?:\n").capitalize().strip() + "!"
)

# Check the length of the user input
nickname = input("What's your nickname?: ".strip())
lenght = len(nickname)
print(f"Your name is this lenght: {lenght}")

# Rules
"""
Don't have spaces between words
Don't start with numbers
Don't use special words like print or input
Choose simple words that are less likely to become typos
Check the company style guidelines if you start work at a company
"""
