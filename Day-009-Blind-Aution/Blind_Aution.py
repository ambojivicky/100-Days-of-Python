import art
print(art.logo)

def find_highest_bidder(bidding_dictionary):
    highest_bidder = 0
    for bidder in bidding_dictionary:
        bidder_amount = bidding_dictionary[bidder]
        if bidder_amount > highest_bidder:
            highest_bidder = bidder_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bidder}.")

bids = {}
continue_bidding = True
while continue_bidding:
    name = input("What is your name: ")
    price = int(input("What is your Bid: $"))
    bids[name] = price
    should_continue = input("Are there any bids? Type 'yes' or 'no'. \n ").lower()
    if should_continue == "no":
        continue_bidding = False
        find_highest_bidder(bids)
    elif should_continue == "yes":
        print("\n" * 30)
