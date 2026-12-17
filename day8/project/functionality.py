def user_format() -> dict:

    name_user = input("What is your name?: ").capitalize()
    while not name_user.isalpha() or name_user.isspace():
        print(f"Something went wrong please write your name correctly")
        name_user = input("What is your name?: ").capitalize()

    surname_user = input("What is your surname?: ").capitalize()
    while not surname_user.isalpha() or surname_user.isspace():
        print(f"Something went wrong please write your name correctly")
        surname_user = input("What is your surnema?: ").capitalize()

    full_name_str = name_user + " " + surname_user
    user_last_word = name_user[-1]

    if user_last_word in ["a"]:
        mr_or_ms = "Ms"

    else:
        mr_or_ms = "Mr"

    user_information = {
        "name": name_user,
        "surname": surname_user,
        "last word": user_last_word,
        "full name": full_name_str,
        "mr or ms": mr_or_ms,
    }
    return user_information


def bid() -> int: 
    your_bid = input("What is your bid?: $")
    while not your_bid.isdigit():  # False (cambia True), #False
        your_bid = input("please write correctly\nWhat is your bid?: $")

    print(f"You bid ${your_bid}")
    return int(your_bid)


def higgest_bid_def(bids: dict[str, int]) -> tuple[str,  int] :
    
    amount_higgest = 0
    name_higgest = ""

    for name in bids:
            amount = bids[name]
            if amount > amount_higgest:
                amount_higgest = amount
                name_higgest = name
    return (name_higgest, amount_higgest)
