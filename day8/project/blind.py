import art
from functionality import bid, user_format, higgest_bid_def

print(art.logo)

# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary


should_continue = True
information_bids = {}

while should_continue:

    user = user_format()
    name = user["name"]
    surname = user["surname"]
    full_name_str = user["full name"]
    sex = user["mr or ms"]
    bid_amount = bid()
    go_on = ""
    information_bids[full_name_str] = bid_amount

    print(f"Wellcome {sex}. {surname}")

    while not go_on in ["YES", "NO"]:
        go_on = input("Are there any other bidders? Type 'yes or 'no'.").strip().upper()
        if go_on == "NO":
            should_continue = False

    bidders = higgest_bid_def(information_bids)
    higgest_name = bidders[0]
    higgest_amount = bidders[1]

    information_bids[higgest_name] = higgest_amount

    if should_continue == False:
        print(f"The bid who wins is {higgest_name} with ${higgest_amount}")
