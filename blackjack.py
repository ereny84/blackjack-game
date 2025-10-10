import random
import time


def log_operation(player, dealer, player_points, dealer_points, winner, bet_size):
    # log_file = "C:/Users/Eren/Desktop/Coding/Python/Projects/Blackjack/bj_log.txt".
    # you can use the above method if you want to save the log file to a specific location.
    # all you need to do is change the "bj_log2.txt" to your desired location.

    with open("bj_log2.txt", "a", encoding="utf-8") as file:
        file.write(
            f"Dealer: {dealer}, Dealer Points: {dealer_points}, Player: {player}, Player Points: {player_points}, Winner: {winner}, Bet Size: ${bet_size}.\n")
        file.write("-" * 30 + "\n")


balance = 500

values = ['A', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'K', 'Q', 'J']

suits = ["♠", "♥", "♦", "♣"]

deck = []

player = []

dealer = []


def calculate_points(hand):
    total = 0
    aces = 0

    for value, suit in hand:
        if str(value).isdigit():
            total += int(value)

        elif value in ['J', 'K', 'Q']:
            total += 10

        else:
            total += 11
            aces += 1

    while total > 21 and aces:
        total -= 10
        aces -= 1

    return total


play = 1

while play == 1:

    deck = []
    while True:
        try:
            bet_size = int(input("Please enter the bet amount = "))
            if bet_size <= balance and bet_size != 0:
                break

            else:
                print("Your balance is not enough.")

        except ValueError:
            print("You have to enter an integer.")

    for value in values:
        for suit in suits:
            deck.append((value, suit))

    player = []

    dealer = []

    random.shuffle(deck)
    player.append(deck.pop())
    dealer.append(deck.pop())
    player.append(deck.pop())
    dealer.append(deck.pop())

    player_points = calculate_points(player)
    dealer_visible_points = calculate_points([dealer[0]])
    dealer_actual_points = calculate_points(dealer)

    print("\nPlayer's hand: ", player, "Points: ", player_points)

    print("Dealer's hand: ", [dealer[0], "??"],
          "Points: ", dealer_visible_points)
    
    print("\n")

    player_blackjack = (player_points == 21 and len(player) == 2)
    count = 1

    while player_points < 21:
        choice = input("Choose hit, stand or double = ")

        if choice.lower() == "hit":
            print("\nPlayer is hitting...")
            time.sleep(1.5)
            player.append(deck.pop())
            player_points = calculate_points(player)
            print("Player's hand:", player, "Points:", player_points)
            count += 1

        elif choice.lower() == "stand":
            print("\nStanding...")
            time.sleep(1.5)
            player_points = calculate_points(player)
            count += 1
            break

        elif choice.lower() == "double" and count == 1:
            print("\nDoubling...")
            time.sleep(1.5)
            bet_size = bet_size * 2

        else:
            continue

    player_bust = player_points > 21
    dealer_blackjack = (dealer_actual_points == 21 and len(dealer) == 2)
    
    print("Dealer's hand:", dealer, "Points:", dealer_actual_points)
    while dealer_actual_points < 17 and player_blackjack != True and player_bust != True:

        print("\nDealer is hitting...")
        time.sleep(1.5)
        dealer.append(deck.pop())
        dealer_actual_points = calculate_points(dealer)
        print("\nDealer's hand:", dealer, "Points:", dealer_actual_points)

    if player_blackjack and dealer_blackjack:
        print("\nBoth have Blackjack! It's a push.")
        print("\nYour new balance is ${}." .format(balance))
        winner = "Tie"

    elif player_blackjack:
        print("\nCongrats! You got a Blackjack!")
        balance = balance + 2.5 * bet_size
        print("\nYour new balance is ${}." .format(balance))
        winner = "Player"

    elif dealer_blackjack:
        print("\nDealer has Blackjack! Dealer wins.")
        balance = balance - bet_size
        print("\nYour new balance is ${}." .format(balance))
        winner = "Dealer"

    elif player_points > 21:
        print("\nDealer wins!")
        balance = balance - bet_size
        print("\nYour new balance is ${}." .format(balance))
        winner = "Dealer"

    elif dealer_actual_points > 21:
        print("\nPlayer wins!")
        balance = balance + 2*bet_size
        print("\nYour new balance is ${}." .format(balance))
        winner = "Player"

    elif player_points > dealer_actual_points:
        print("\nPlayer wins!")
        balance = balance + 2*bet_size
        print("\nYour new balance is ${}." .format(balance))
        winner = "Player"

    elif dealer_actual_points > player_points:
        print("\nDealer wins!")
        balance = balance - bet_size
        print("\nYour new balance is ${}." .format(balance))
        winner = "Dealer"

    else:
        print("\nPush! It's a tie.")
        print("\nYour new balance is ${}." .format(balance))
        winner = "Tie"

    play = 0
    log_operation(player, dealer, player_points, dealer_actual_points, winner, bet_size)

    while True:
        try:
            play = int(input("\nWanna play again? (1 to play, 2 to quit) = "))
            if play == 1 or play == 2:
                break

            else:
                print("\nYou have to type 1 or 2.")

        except ValueError:
            print("You have to type 1 or 2.")

print("Program is closing...")
time.sleep(2)
quit()
