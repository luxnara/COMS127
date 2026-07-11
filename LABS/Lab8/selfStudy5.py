# Yaren Congara
# 2026-04-04
# Lab 8
# Description: This program is a small trivia quiz game. It asks multiple-choice
# questions, checks the user's answers, keeps score, and gives feedback at the end.
# Start time: 10:00
# End time: 11:00

def askQuestion(question, options, correctAnswer):
   
    print(question)
    for option in options:
        print(option)

    userAnswer = input("Enter your answer: ").upper()

    while userAnswer not in ["A", "B", "C", "D"]:
        userAnswer = input("Please enter A, B, C, or D: ").upper()

    if userAnswer == correctAnswer:
        print("Correct!")
        return 1
    else:
        print("Incorrect. The correct answer was", correctAnswer)
        return 0


def showResults(score, totalQuestions):
    
    print("Quiz complete.")
    print("Your score:", score, "out of", totalQuestions)

    percent = (score / totalQuestions) * 100
    print("Percentage:", percent)

    if percent == 100:
        print("Excellent job!")
    elif percent >= 80:
        print("Great work!")
    elif percent >= 60:
        print("Not bad.")
    else:
        print("You should practice more.")


def main():
    questions = [
        {
            "question": "Which data type stores key-value pairs?",
            "options": ["A. List", "B. String", "C. Dictionary", "D. Integer"],
            "answer": "C"
        },
        {
            "question": "What does .lower() do to a string?",
            "options": ["A. Makes it uppercase", "B. Makes it lowercase", "C. Splits it", "D. Removes spaces"],
            "answer": "B"
        },
        {
            "question": "Which loop continues while a condition is True?",
            "options": ["A. for loop", "B. while loop", "C. if statement", "D. input loop"],
            "answer": "B"
        },
        {
            "question": "What does len('hello') return?",
            "options": ["A. 4", "B. 5", "C. 6", "D. 'hello'"],
            "answer": "B"
        },
        {
            "question": "Which symbol is used to check equality?",
            "options": ["A. =", "B. :=", "C. ==", "D. !="],
            "answer": "C"
        }
    ]

    score = 0
    totalQuestions = len(questions)

    print("Welcome to the Python Trivia Quiz!")
    print("Answer each question by typing A, B, C, or D.")

    for q in questions:
        score = score + askQuestion(q["question"], q["options"], q["answer"])

    showResults(score, totalQuestions)


if __name__ == "__main__":
    main()