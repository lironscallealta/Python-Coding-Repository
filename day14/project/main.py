from data import resources, MENU
import art

# to write emojis windows + .

# TODO: 1 print the report
# TODO: 2

# print(art.coffee_ASCII)


def type_of_coffes() -> None:
    counter = 0
    print("What would you like?: ", end="")
    for name in MENU:
        print(end= name.capitalize())
        counter += 1

        if len(MENU) == counter:
            print(end="")
        else:
            print(end=", ")

type_of_coffes()
coffe_choice = input(f":\n")