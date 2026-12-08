import random

secret_number = random.randint(1, 10)

print("Welcome to Number Guessing Game!")

guess = int(input("Guess a number between 1 and 10: "))

if guess == secret_number:
    print("Congratulations! Correct guess!")
else:
    print("Sorry! The correct number was:", secret_number)
