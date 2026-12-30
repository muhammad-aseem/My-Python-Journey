# Blind Auction

**Day 9 — 100 Days of Code: The Complete Python Pro Bootcamp**

A command-line Python program that collects bids privately (by pushing the previous entries out of view), stores them in a dictionary, and announces the highest bidder once the auction ends.

## How it works

1. Ask the bidder for their name and an integer bid.
2. Store the bidder's name as a dictionary key and the amount as its value.
3. Ask whether another bidder wants to participate.
4. If the answer is `yes`, print blank lines and repeat the process.
5. If the answer is `no`, exit the bidding loop.
6. Pass the completed dictionary to `find_highest_bidder()`.
7. Compare every bid against the current highest bid and update the winner whenever a larger bid is found.
8. Display the winner's name and bidding amount.

## Python concepts used

| Concept | How it is used |
| --- | --- |
| Dictionary | Stores bidder names and their corresponding bid amounts in `bids`. |
| Key-value assignment | `bids[name] = price` adds or updates a bidder's entry. |
| Variables | Store names, prices, the highest bid and the winner. |
| Boolean flag | `continue_bidding` controls whether bidding remains open. |
| `while` loop | Repeats the input process until no more bidders remain. |
| `for` loop | Iterates through every bidder in the dictionary. |
| `if` / `elif` | Determines whether to stop, continue or update the winning bid. |
| Comparison operators | `==` compares responses; `>` checks whether a bid is higher. |
| Function and parameter | `find_highest_bidder(bidding_dict)` receives the dictionary and determines the winner. |
| Local variables | `highest_bid`, `winner` and `bid_amount` are used inside the function. |
| F-strings | Format the winner's name and amount into the final message. |
| String repetition | `"\\n" * 100` pushes earlier bids out of view. |

## Functions and methods

| Function or method | Purpose |
| --- | --- |
| `input()` | Receives text entered by the user. |
| `int()` | Converts a bid from text to an integer. |
| `.lower()` | Normalises the yes/no response to lowercase. |
| `print()` | Displays blank lines and the final auction result. |
| `find_highest_bidder(bidding_dict)` | User-defined function that compares bids and prints the result. |

## Example

| Bidder | Bid |
| --- | ---: |
| Harry | $500 |
| Ron | $800 |
| Draco | $300 |

Example output:

```text
The winner of the silent auction is Ron with a bid of $800.
```

## Run the project

Requires Python 3. No external libraries or packages are required.

From the repository root:

```bash
python Blind-Auction/main.py
```

On Windows, you can also use `py Blind-Auction/main.py`.

## What I learned

- How to add and retrieve dictionary entries dynamically.
- How to control a loop using a Boolean flag.
- How to pass a dictionary into a function.
- How to track the maximum value and its associated key manually.
- How to combine loops, conditions, functions and user input in one project.

## Current limitations

This is a beginner learning project, not a secure auction platform. It assumes positive integer bids and unique bidder names. A duplicate name replaces its earlier bid; equal highest bids favour the first matching bidder in dictionary order. Non-integer input is not validated, and if no bid is positive, the program does not identify a winner. Blank lines hide previous bids on screen but do not remove terminal history.
