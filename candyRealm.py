#Yaren Congara 
#4-30-2026
#assignment #6
#This code allows you to play a version of Candy Land Game

import random


COLORS = ["P", "D", "E", "V", "L", "N"]

BOARD = ["P", "D", "D", "V", "N", "L", "P", "E", "V", "E", "L", "L", "D", "V", "N", "E", "D", "V", "L"]


def print_header():
    print("Candy Realm!")
    print("By: Yaren Congara")
    print("[COM S 127 1]")
  


def print_instructions():
    print()
    print("INSTRUCTIONS")
    print("There are always 4 players.")
    print("You choose how many of the players are human: 1, 2, 3, or 4.")
    print("Everyone starts at START.")
    print("On each turn, the player uses the first card in the deck.")
    print("The card tells the player which candy type to move to next.")
    print("If there is no matching candy type ahead, the player moves to GOAL.")
    print("The first player to reach GOAL wins.")
    print("Human players may draw, shuffle, or quit.")
    print("Computer players draw automatically, but sometimes shuffle.")
    print()
    input("Press [ENTER] to return to the main menu...")


def integer(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))

            if value < low or value > high:
                print("Please enter a number from", low, "to", high)
            else:
                return value

        except ValueError:
            print("Invalid input. Please enter a whole number.")


def menuChoice(prompt, valid_choices):
    while True:
        choice = input(prompt).lower().strip()

        if choice in valid_choices:
            return choice

        print("Invalid choice. Please try again.")


def createDeck(copies_per_card):
    deck = []

    for candy in COLORS:
        for i in range(copies_per_card):
            deck.append(candy)

    random.shuffle(deck)
    return deck


def createPlayers(human_count):
    players = []

    for i in range(4):
        if i < human_count:
            players.append("HUMAN")
        else:
            players.append("COMPUTER")

    return players


def displayBoard(player_positions, deck):
    print()
    print("-" * 65)

    spaces = ["START"] + BOARD + ["GOAL!"]

    for i in range(len(spaces)):
        space_name = spaces[i]

        players_here = []

        for player_index in range(len(player_positions)):
            position = player_positions[player_index]

        
            if position == -1 and i == 0:
                players_here.append(str(player_index + 1))
            elif position == len(BOARD) and i == len(spaces) - 1:
                players_here.append(str(player_index + 1))
            elif position == i - 1:
                players_here.append(str(player_index + 1))

        if len(players_here) > 0:
            print(space_name + "[" + ",".join(players_here) + "]", end=" ")
        else:
            print(space_name, end=" ")

    print()
    print("CARDS:", " ".join(deck))
 


def drawCard(deck):
    card = deck.pop(0)
    deck.append(card)
    return card


def movePlayer(current_position, card):
    start_index = current_position + 1

    for i in range(start_index, len(BOARD)):
        if BOARD[i] == card:
            return i

    return len(BOARD)


def takeHumanTurn(player_number, player_positions, deck):
    top_card = deck[0]

    prompt = (
        "Player " + str(player_number)
        + ": Would you like to [d]raw a "
        + top_card
        + " card, [s]huffle the deck, or [q]uit?: "
    )

    choice =menuChoice(prompt, ["d", "s", "q"])

    if choice == "q":
        print("Player", player_number, "quit the current game.")
        return "quit"

    if choice == "s":
        random.shuffle(deck)
        print("Player", player_number, "(HUMAN) has shuffled the deck!")
        return "continue"

    card = drawCard(deck)
    old_position = player_positions[player_number - 1]
    new_position = movePlayer(old_position, card)

    player_positions[player_number - 1] = new_position

    print("Player", player_number, "(HUMAN) has drawn:", card)

    if new_position == len(BOARD):
        print("Player", player_number, "(HUMAN) moves to GOAL!")
    else:
        spaces_moved = new_position - old_position
        print("Player", player_number, "(HUMAN) moves forward", spaces_moved, "spaces!")

    return "continue"


def takeComputerTurn(player_number, player_positions, deck):
    
    should_shuffle = random.randint(1, 5) == 1

    if should_shuffle:
        random.shuffle(deck)
        print("Player", player_number, "(COMPUTER) has shuffled the deck!")
        return

    card = drawCard(deck)
    old_position = player_positions[player_number - 1]
    new_position = movePlayer(old_position, card)

    player_positions[player_number - 1] = new_position

    print("Player", player_number, "(COMPUTER) has drawn:", card)

    if new_position == len(BOARD):
        print("Player", player_number, "(COMPUTER) moves to GOAL!")
    else:
        spaces_moved = new_position - old_position
        print("Player", player_number, "(COMPUTER) moves forward", spaces_moved, "spaces!")


def checkWinner(player_positions):
    for i in range(len(player_positions)):
        if player_positions[i] == len(BOARD):
            return i + 1

    return None


def playGame():
    human_count = integer("How Many Human Players [1] - [4]?: ", 1, 4)
    copies_per_card = integer("How Many Copies Of Each Card [1] - [5]?: ", 1, 5)

    players = createPlayers(human_count)
    player_positions = [-1, -1, -1, -1]
    deck = createDeck(copies_per_card)

    winner = None
    current_player = 0
    total_turns = 0
    max_turns = 500

    while winner is None and total_turns < max_turns:
        displayBoard(player_positions, deck)

        player_number = current_player + 1

        if players[current_player] == "HUMAN":
            result = takeHumanTurn(player_number, player_positions, deck)

            if result == "quit":
                print("Returning to the main menu.")
                input("Press [ENTER] to continue...")
                return

        else:
            takeComputerTurn(player_number, player_positions, deck)

        winner = checkWinner(player_positions)

        if winner is not None:
            displayBoard(player_positions, deck)
            print("Player", winner, "wins Candy Realm!")
            input("Press [ENTER] to return to the main menu...")
            return

        input("Press [ENTER] To Continue...")

        current_player = (current_player + 1) % 4
        total_turns += 1

    print("The game took longer than it should, so it ends here")
    print("Returning to the main menu.")
    input("Press [ENTER] to continue...")


def main():
    print_header()

    while True:
        choice = menuChoice(
            "MAIN MENU: [p]lay game, [i]nstructions, or [q]uit?: ",
            ["p", "i", "q"]
        )

        if choice == "p":
            playGame()
            print_header()

        elif choice == "i":
            print_instructions()
            print_header()

        elif choice == "q":
            print("Thanks for playing Candy Realm!")
            break


if __name__ == "__main__":
    main()