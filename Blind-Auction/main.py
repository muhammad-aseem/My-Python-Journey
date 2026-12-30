"""Day 9: Blind Auction — 100 Days of Python."""

bids = {}
continue_bidding = True

# Collect bids until there are no more bidders.
while continue_bidding:
    name = input("What is your name? ")
    price = int(input("What is your bid? $"))

    bids[name] = price

    should_continue = input(
        "Are there any more bidders? Type 'Yes' or 'No':\n"
    ).lower()

    if should_continue == "no":
        continue_bidding = False
    elif should_continue == "yes":
        print("\n" * 100)


def find_highest_bidder(bidding_dict):
    """Compare all bids and announce the winner."""
    highest_bid = 0
    winner = ""

    for bidder in bidding_dict:
        bid_amount = bidding_dict[bidder]

        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder

    print(
        f"The winner of the silent auction is {winner} "
        f"with a bid of ${highest_bid}."
    )


find_highest_bidder(bids)
