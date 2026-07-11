# Yaren Congara                                                   3-4-2026
# Assignment #3
#This code allows you to play a game againt either a human or a computer. The purpose of the game is to not take the last item in a row.

import random


def print_header():
    print("NIMGRAB!")
    print("By: Yaren Congara")
    print("[COM S 1270]")
    print()


def print_rules():
    print("RULES:")
    print("Players remove items in turns")
    print("A player can take 1 to 3 items per turn")
    print("You cannot take more items than are left.")
    print("Taking the final item makes you lose the game.")


def print_items(items):
    print(f"Items left: {items}")
    print("| " * items)


def human(items):
    while True:
        take = int(input("How many items do you want to take [1-3]?: "))
        if take < 1 or take > 3 or take > items:
            print("ERROR: Invalid choice. Please choose again.")
        else:
            return take


def computer(items):
    if items == 1:
        return 1
    if items == 2:
        return 1
    if items == 3:
        return 2
    return random.randint(1, 3)


def play_game(vs_computer):

    items = random.randint(20, 25)
    turn = 1

    while items > 0:

        print_items(items)

        if vs_computer:

            if turn == 1:
                take = human(items)
                items = items - take

                if items == 0:
                    print("Human took the last item. Computer wins!")
                    break

                turn = 2

            else:
                take = computer(items)
                print(f"Computer takes: {take}")
                items -= take

                if items == 0:
                    print("Computer took the last item. Human wins!")
                    break

                turn = 1

        else:

            take = human(items)
            items -= take

            if items == 0:
                print(f"Player {turn} took the last item. Player {3-turn} wins!")
                break

            turn = 3 - turn


def main():

    print_header()

    while True:

        choice = input("Do you want to [p]lay, read the [r]ules, or [q]uit?: ")

        if choice == "q":
            print("Goodbye!")
            break

        elif choice == "r":
            print_rules()

        elif choice == "p":

            while True:
                mode = input("Do you want to play against [h]uman or [c]omputer?: ")

                if mode == "c":
                    play_game(True)
                    break

                elif mode == "h":
                    play_game(False)
                    break


if __name__ == "__main__":
    main()