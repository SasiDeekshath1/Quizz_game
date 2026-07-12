print("*****************")
print("Welcome to sasiraj's Quizz Gaming")

question_bank = [
    {"Text": "Who Created this project?", "answer": "A"},
    {"Text": "In which year was Python invented?", "answer": "D"},
    {"Text": "Who invented Python?", "answer": "B"},
    {"Text": "Which symbol is used for comments in Python?", "answer": "C"},
    {"Text": "What keyword is used to define a class in Python?", "answer": "B"},
]

options = [
    ["A. Sasiraj", "B. Santhosh", "C. Syamala", "D. Madusudhan"],
    ["A. 1950s", "B. 1960s", "C. 1970s", "D. 1980s"],
    ["A. Dev", "B. Guido van Rossum", "C. Garbial", "D. Stev"],
    ["A. //", "B. /* */", "C. #", "D. (blank)"],
    ["A. Function", "B. Class", "C. Define", "D. Object"],
]

score = 0


def check_answer(user_guess, correct_answer):
    if user_guess == correct_answer:
        return True
    else:
        return False


for question_num in range(len(question_bank)):
    print("***************")
    print(question_bank[question_num]["Text"])

    for option in options[question_num]:
        print(option)

    guess = input("Enter your answer(A/B/C/D): ").upper()
    is_correct = check_answer(guess, question_bank[question_num]["answer"])

    if is_correct:
        print("Correct Answer")
        score += 1
    else:
        print("Incorrect Answer")
        print(f"The correct answer is {question_bank[question_num]['answer']}")

print(f"Your Final score: {score}")