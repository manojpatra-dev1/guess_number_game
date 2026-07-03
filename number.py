import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)
guess_count = 0
guessed = False

print("Welcome to Guess the Number Game!")
print("I have a number between 1 and 100. Try to guess it!")
print()

# Game loop
while not guessed:
    try:
        # Take input from the user
        user_input = input("Enter your guess (1-100): ")
        guess = int(user_input)

        # Validate input
        if guess < 1 or guess > 100:
            print("Please enter a valid number between 1 and 100!")
            continue

        guess_count += 1

        # Check if guess is correct
        if guess == secret_number:
            guessed = True
            score = 100 - guess_count
            print()
            print(" Correct! You guessed the number!")
            print(f"The number was: {secret_number}")
            print(f"Total guesses: {guess_count}")
            print(f"Your score: {score}")

        # Check if guess is greater than secret number
        elif guess > secret_number:
            print(f"Your guess {guess} is GREATER than the number. Try again!")

        # Check if guess is lesser than secret number
        else:
            print(f"Your guess {guess} is LESSER than the number. Try again!")

    except ValueError:
        print("Invalid input! Please enter a number.")

print()
print("Thanks for playing!")