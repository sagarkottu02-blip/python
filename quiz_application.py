questions = [
    ("What is the capital of India?", "delhi"),
    ("What is 5 + 5?", "10"),
    ("Which language is used for web pages?", "html"),
    ("How many days are in a week?", "7"),
    ("What is 10 * 2?", "20"),
    ("Which planet is known as the Red Planet?", "mars"),
    ("What is the extension of Python files?", ".py"),
    ("Which keyword defines a function?", "def"),
    ("What is 100 / 10?", "10"),
    ("Which language is used for database queries?", "sql")
]

score = 0

for question, answer in questions:
    print("\n", question)
    user_answer = input("Your answer: ").lower().strip()

    if user_answer == answer:
        print("Correct!")
        score += 1
    else:
        print("Wrong! Correct answer:", answer)

print("\nFinal Score:", score, "/ 10")
print("Percentage:", score * 10, "%")