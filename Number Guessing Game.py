import random

lowest_number = 0
highest_number = 1000
answer = random.randint(lowest_number, highest_number)
guesses = 0
is_running = True

print("Welcome to the Number Guessing Gamee!")
print(f"Select a number between {lowest_number} and {highest_number}")

while is_running:
    guess = input("Enter your guess: ")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < lowest_number or guess > highest_number:
            print("The number is out of range. Please try again.")
            print(f"Please select a number between {lowest_number} and {highest_number}")
        elif guess < answer:
            print("Too low, try again.")
        elif guess>answer:
            print("Too high, try again.")
        else:
            print(f"Correct! The answer is {answer}.")
            print(f"Number of guesses it took: {guesses}")
            is_running = False


    else:
        print("Invalid Guess.")
        print(f"Please select a number between {lowest_number} and {highest_number}")
