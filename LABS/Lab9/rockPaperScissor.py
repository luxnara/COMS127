#Yaren Congara
#04-06-2026
#Lab 9#
#This code allows the user to play rock-paper-scissors with computer
import random

def generateComputerMove():
    options = ("Rock", "Paper", "Scissors")
    return random.choice(options)


def determineWinner(move1, move2):
    if move1 == move2:
        return "Draw"

    if (move1 == "Rock" and move2 == "Scissors") or \
       (move1 == "Scissors" and move2 == "Paper") or \
       (move1 == "Paper" and move2 == "Rock"):
        return move1
    else:
        return move2
    

def playRound(humanMove):
    computerMove = generateComputerMove()
    winner = determineWinner(humanMove, computerMove)

    while winner == "Draw":
        print("Draw! Replaying round...")
        computerMove = generateComputerMove()
        winner = determineWinner(humanMove, computerMove)

    print(f"Computer chose: {computerMove}")

    if winner == humanMove:
        return "Human Wins!"
    else:
        return "Computer Wins!"


def main():
    rounds = int(input("Enter an odd number of rounds: "))
    while rounds % 2 == 0 or rounds <= 0:
        rounds = int(input("Please enter a POSITIVE ODD number: "))

    humanWins = 0
    computerWins = 0
    needed = (rounds // 2) + 1

    while humanWins < needed and computerWins < needed:
        move = input("Enter Rock, Paper, or Scissors: ").title()
        while move not in ["Rock", "Paper", "Scissors"]:
            move = input("Invalid. Enter Rock, Paper, or Scissors: ").title()

        result = playRound(move)
        print(result)

        if result == "Human Wins!":
            humanWins += 1
        else:
            computerWins += 1

        print(f"Score -> Human: {humanWins}, Computer: {computerWins}")

    print("\nGame Over!")

    if humanWins > computerWins:
        print("Human wins the game!")
    else:
        print("Computer wins the game!")


if __name__ == "__main__":
    main()