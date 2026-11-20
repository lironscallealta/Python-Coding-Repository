"""Create a greeting for your program.
Ask the user for the city that they grew up in and store it in a variable.
Ask the user for the name of a pet and store it in a variable.
Combine the name of their city and pet and show them their band name.
Hint 1
Make sure the input cursor shows on a new line
"""
city = input("What city did you grow up?: ").capitalize().strip()
pet = input("what name have your pet?: ").capitalize().strip()
band_name = city + " " + pet
print("Your band should call: " + band_name)