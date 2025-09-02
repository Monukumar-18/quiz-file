# # Simple Quiz App in Python

questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. Paris", "B. London", "C. Rome", "D. Berlin"],
        "answer": "A"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["A. Python", "B. HTML", "C. Java", "D. C++"],
        "answer": "B"
    },
    {
        "question": "Who developed Python?",
        "options": ["A. Dennis Ritchie", "B. James Gosling", "C. Guido van Rossum", "D. Elon Musk"],
        "answer": "C"
    }
]

score = 0

print("Welcome to the Quiz!\n")

for i, q in enumerate(questions, 1):
    print(f"Q{i}: {q['question']}")
    for option in q['options']:
        print(option)
    user_ans = input("Your answer (A/B/C/D): ").upper()

    if user_ans == q['answer']:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong. The correct answer is {q['answer']}.\n")

print(f"🎉 Quiz finished! Your score: {score}/{len(questions)}")




# ## TRUE FAlse quiz
# # True/False Quiz App

# questions = [
#     {
#         "question": "Python is a programming language. (True/False)",
#         "answer": "True"
#     },
#     {
#         "question": "The Earth is flat. (True/False)",
#         "answer": "False"
#     },
#     {
#         "question": "HTML is used for structuring web pages. (True/False)",
#         "answer": "True"
#     },
#     {
#         "question": "5 + 7 = 13. (True/False)",
#         "answer": "False"
#     }
# ]

# score = 0

# print("🌟 Welcome to the True/False Quiz!\n")

# for i, q in enumerate(questions, 1):
#     print(f"Q{i}: {q['question']}")
#     user_ans = input("Your answer: ").strip().capitalize()

#     if user_ans == q['answer']:
#         print("✅ Correct!\n")
#         score += 1
#     else:
#         print(f"❌ Wrong. Correct answer: {q['answer']}\n")

# print(f"🏁 Quiz Complete! Your Score: {score}/{len(questions)}")

