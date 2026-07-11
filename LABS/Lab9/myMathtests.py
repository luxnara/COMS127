#Yaren Congara
#04-06-2026
#Lab 9
#tests for rock paper scissor

from rockPaperScissor import generateComputerMove, determineWinner, playRound


def test_generateComputerMove():
    options = ("Rock", "Paper", "Scissors")
    move = generateComputerMove()
    assert move in options


def test_determineWinner():
    assert determineWinner("Rock", "Paper") == "Paper"
    assert determineWinner("Paper", "Scissors") == "Scissors"
    assert determineWinner("Scissors", "Rock") == "Rock"

    assert determineWinner("Paper", "Rock") == "Paper"
    assert determineWinner("Scissors", "Paper") == "Scissors"
    assert determineWinner("Rock", "Scissors") == "Rock"

    assert determineWinner("Rock", "Rock") == "Draw"
    assert determineWinner("Paper", "Paper") == "Draw"
    assert determineWinner("Scissors", "Scissors") == "Draw"


def test_playRound(monkeypatch):
    monkeypatch.setattr("rockPaperScissor.generateComputerMove", lambda: "Scissors")
    result = playRound("Rock")
    assert result == "Computer Wins!"