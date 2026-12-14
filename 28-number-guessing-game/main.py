import random

lowest_num = 1
highest_num = 100

answer = random.randint(lowest_num, highest_num)
guesses = 0
is_running = True

print("Python Number Guessing Game")
print(f"Select a number between {lowest_num} and {highest_num}.")

while is_running:
    guess = input("Enter your guess: ")

    if guess.isdigit():
        guess = int(guess)

        if guess < lowest_num or guess > highest_num:
            print(f"Please enter a number between {lowest_num} and {highest_num}.")
        elif guess < answer:
            guesses += 1
            print("Too low! Try again.")
        elif guess > answer:
            guesses += 1
            print("Too high! Try again.")
        else:
            guesses += 1
            print(f"CORRECT! The answer was {answer}")
            print(f"Number of guesses: {guesses}")
            is_running = False
    else:
        print(f"Please enter a number between {lowest_num} and {highest_num}.")
