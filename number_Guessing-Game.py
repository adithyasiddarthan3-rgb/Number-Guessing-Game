import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

# Variable to count the number of attempts
attempts = 0

print("=== Number Guessing Game ===")
print("I have selected a number between 1 and 100.")
print("Try to guess it!")

while True:
    try:
        # Get user input
        guess = int(input("Enter your guess: "))
        attempts += 1

        # Check the guess
        if guess < secret_number:
            print("Too Low!")
        elif guess > secret_number:
            print("Too High!")
        else:
            print(f"\nCongratulations! You guessed the number {secret_number}.")
            print(f"You took {attempts} attempts.")
            break

    except ValueError:
        print("Please enter a valid number.")
