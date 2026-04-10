import random

def start_game():
    secret_number = random.randint(1, 10)
    print("--- Welcome to the Number Guessing Game! ---")
    print("I'm thinking of a number between 1 and 10.")

    while True:
        guess = int(input("Enter your guess: "))

        if guess == secret_number:
            print(f"🎉 Correct! The number was {secret_number}.")
            break
        elif guess < secret_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")

if __name__ == "__main__":
    start_game()