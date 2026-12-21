import art
from functionality import bid, user_format, highest_bid

print(art.logo)

# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary


should_continue = True
bids = {}

while should_continue:

    user = user_format()
    name = user["name"]
    surname = user["surname"]
    full_name_str = user["full name"]
    sex = user["mr or ms"]
    bid_amount = bid()
    more_bidders = ""
    bids[full_name_str] = bid_amount

    print(f"Wellcome {sex}. {surname}")

    while more_bidders not in ["YES", "NO"]:
        more_bidders = input("Are there any other bidders? Type 'yes or 'no'.").strip().upper()
        if more_bidders == "NO":
            should_continue = False

    bidders = highest_bid(bids)
    highest_name = bidders[0]
    highest_amount = bidders[1]

    bids[highest_name] = highest_amount

    if not should_continue:
        print(f"The bid who wins is {highest_name} with ${highest_amount}")
