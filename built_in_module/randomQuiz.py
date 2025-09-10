import random
questions = [
    "What is Python?",
    "Explain OOPs?",
    "What is Inheritance?",
    "What is Polymorphism?",
    "What is Encapsulation?",
]

print("Your Quiz Questions:")
print(random.sample(questions, 3))   # 3 random questions
