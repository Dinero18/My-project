import random

# List of baby questions
questions = [
    "Why is the sky blue?",
    "Why do parents go to work?",
    "Why is the grass green?",
    "What is a bed?",
    "Why do dogs bark?",
    "Why is water wet?",
    "Why are you tall?"
]

print("Baby: Hello! I want to talk. (Say 'just because' to stop.)")

while True:
    # Baby picks a random question
    question = random.choice(questions)
    print("Baby:", question)

    # Get user response
    answer = input("You: ")

    # Check if user wants to stop
    if answer.strip().lower() == "just because":
        print("Baby: Oh... okay! Bye bye ")
        break