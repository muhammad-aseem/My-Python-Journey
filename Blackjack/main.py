import random
import art


# -------------------- Card Distribution --------------------

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)


# -------------------- Score Calculation --------------------

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    while sum(cards) > 21 and 11 in cards:
        cards.remove(11)
        cards.append(1)

    return sum(cards)


# -------------------- Winner Comparison --------------------

def compare(user_score, computer_score):
    if user_score == computer_score:
        return "Draw! Both players have equal scores."

    elif computer_score == 0:
        return "You lose! Computer has Blackjack."

    elif user_score == 0:
        return "You win! You have Blackjack."

    elif user_score > 21:
        return "You went over 21. You lose!"

    elif computer_score > 21:
        return "Computer went over 21. You win!"

    elif user_score > computer_score:
        return "You win! Your score is higher."

    else:
        return "You lose! Computer's score is higher."


# -------------------- Main Game --------------------

def play_game():
    print(art.logo)

    user_cards = []
    computer_cards = []

    user_score = 0
    computer_score = 0
    game_state = True

    # Deal initial cards

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    # Player's Turn

    while game_state:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)

        print(f"\nYour Cards: {user_cards}")
        print(f"Current Score: {user_score}")
        print(f"Computer's First Card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            game_state = False

        else:
            draw_card = input(
                "\nType 'y' to draw another card or 'n' to pass: "
            ).strip().lower()

            if draw_card == "y":
                user_cards.append(deal_card())

            elif draw_card == "n":
                game_state = False

            else:
                print("Invalid input. Please enter 'y' or 'n'.")

    # Computer's Turn

    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    # Final Results

    print("\n" + "=" * 50)
    print("                   FINAL RESULTS")
    print("=" * 50)

    print(f"\nYour Final Hand: {user_cards}")
    print(f"Your Final Score: {user_score}")

    print(f"\nComputer's Final Hand: {computer_cards}")
    print(f"Computer's Final Score: {computer_score}")

    print("\n" + "-" * 50)
    print(f"Result: {compare(user_score, computer_score)}")
    print("=" * 50)


# -------------------- Restart System --------------------

while True:
    play_again = input(
        "\nDo you want to play Blackjack? Type 'y' or 'n': "
    ).strip().lower()

    if play_again == "y":
        print("\n" * 100)
        play_game()

    elif play_again == "n":
        print("\nThank you for playing Blackjack!")
        break

    else:
        print("Invalid input. Please enter 'y' or 'n'.")


# -------------------- End of Program --------------------
