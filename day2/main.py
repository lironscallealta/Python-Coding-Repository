# These errors occur when you are using the wrong data type. e.g. len(12345)
# Because you can only give the len()
# function Strings, it will refuse to work and give you a TypeError if you give it a number (Integer).

# Using the type() and print() functions to print out 4 lines into the output area so we get the full collection of data types that we learnt about.
# <class 'str'> <class 'int'> <class 'float'> and <class 'bool'>
print("Types")
number_int = 1
number_float = 1.5
any_string = "Anything you write"
any_boolean = True
print("All the Classes concatenate.")
print(
    f"{type(number_int)} : number int\n{type(number_float)} : number float\n{type(any_string)} : str\n{type(any_boolean)} : bool\n"
)
print("Example concatenation")
print("45" + "45")
print(f"45 + 45")
print(f"{45 + 45}")
print(45 + 45)
print()

# Converting
print("Converting")
convert_to_int = int(number_float)
convert_to_float = float(number_int)
convert_to_str = str(number_float)
covert_to_str_a_bool = str(any_boolean)
print(
    f"{type(convert_to_int)} : {convert_to_int}\n{type(convert_to_float)} : {convert_to_float}"
)
print(
    f"{type(convert_to_str)} : {convert_to_str}\n{type(covert_to_str_a_bool)} : {covert_to_str_a_bool}"
)
print("my age is " + str(20))
print(type(1.1))
print(type("Hi"))
print(type(1))
print(type(False))

# Converting to int
age = int(input("What is your age?\n"))
if age >= 18:
    print("You are old")
else:
    print("You are a kid")
