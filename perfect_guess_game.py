# 🎯 Perfect Guess Game
# The computer generates a random number between 1 and 100
# The player has to guess it in the minimum number of attempts

import random

# Generate a random number
number = random.randint(1, 100)

# Varibles to count the number of guesses
guesses = 0 

print("=" * 40)
print("      🎯 WELCOME TO PERFECT GUESS")
print("=" * 40)
print("I have selected a number between 1 and 100.")
print("Try to guess it in the minimum number of attempts!\n")

# Game loop
while True:

    #Take input form the user
    guess = int(input("Enter your guess: "))

    # Increase the guess counter
    guesses += 1

    #Check the user's guess
    if guess == number:
        print("\n🎉 Congratulations! ")
        print(f"You guessed the correct number: {number}")
        print(f"Total attempts: {guesses}")

        # Performance message
        if guesses <= 3:
            print("🏆 Excellent! You're a guessing master!")

        elif guesses <= 7:
            print("👏 Great job!")

        else:
            print("😊 Good effor! Keep practicing.")

        break

    elif guess > number:
        print("📈 Go LOWER! Try again.\n")

    else:
        print("📉 Go HIGHER! Try again.\n")