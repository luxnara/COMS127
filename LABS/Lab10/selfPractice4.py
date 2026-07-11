# Name: Yaren Congara
# 4-26-2026
# Lab 10
# Description: Simulates a dice battle game between the user and computer.
# Start Time: 8:00
# Stop Time: 9:00

import random


def roll_die():
    return random.randint(1, 6)


def play_round():
    user_roll_1 = roll_die()
    user_roll_2 = roll_die()
    computer_roll_1 = roll_die()
    computer_roll_2 = roll_die()

    user_total = user_roll_1 + user_roll_2
    computer_total = computer_roll_1 + computer_roll_2

    print("You rolled:", user_roll_1, "and", user_roll_2, "=", user_total)
    print("Computer rolled:", computer_roll_1, "and", computer_roll_2, "=", computer_total)

    if user_total > computer_total:
        print("You win this round.")
        return "user"
    elif computer_total > user_total:
        print("Computer wins this round.")
        return "computer"
    else:
        print("Tie round.")
        return "tie"


def main():
    user_score = 0
    computer_score = 0
    ties = 0

    rounds = int(input("How many rounds do you want to play? "))

    for i in range(rounds):
        print()
        print("Round", i + 1)
        winner = play_round()

        if winner == "user":
            user_score += 1
        elif winner == "computer":
            computer_score += 1
        else:
            ties += 1

    print()
    print("Final Results")
    print("-------------")
    print("Your wins:", user_score)
    print("Computer wins:", computer_score)
    print("Ties:", ties)

    if user_score > computer_score:
        print("You won the game.")
    elif computer_score > user_score:
        print("Computer won the game.")
    else:
        print("The game ended in a tie.")


if __name__ == "__main__":
    main()