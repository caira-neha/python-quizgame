import time

# -----------------------------
# Quiz Questions and Answers
# -----------------------------
quiz = {
    "Which function is used to take input from the user?": "input()",
    "Which data type is immutable in Python: list or tuple?": "tuple",
    "Which symbol is used for comments in Python?": "#",
    "What keyword is used to define a function in Python?": "def",
    "Which built-in data type is used to store key-value pairs? ": "dict"
}

# -----------------------------
# Game Logic
# -----------------------------
def play_quiz(quiz):
    print("🎮 Welcome to the Quiz Game!")
    print("You will be asked", len(quiz), "questions.")
    print("Type your answer and press Enter. Let's begin!\n")

    score = 0
    question_num = 1

    for question, answer in quiz.items():
        print(f"Q{question_num}: {question}")
        user_answer = input("Your Answer: ").strip()

        if user_answer.lower() == answer.lower():
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer is: {answer}\n")

        question_num += 1
        time.sleep(1)  

    # Final Score
    print("📊 Quiz Completed!")
    print(f"Your Score: {score}/{len(quiz)}")
    percentage = (score / len(quiz)) * 100
    print(f"Percentage: {percentage:.2f}%")

    if percentage == 100:
        print("🏆 Excellent! You're a quiz master!")
    elif percentage >= 60:
        print("👍 Good job! You passed!")
    else:
        print("😢 Better luck next time!")

# -----------------------------
# Run the Game
# -----------------------------
if __name__ == "__main__":
    play_quiz(quiz)
