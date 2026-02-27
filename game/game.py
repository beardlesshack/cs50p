#Prompts the user for a level, 𝑛. If the user does not input a positive integer, the program should prompt again.
#Randomly generates an integer between 1 and 𝑛, inclusive, using the random module.
#Prompts the user to guess that integer. If the guess is not a positive integer, the program should prompt the user again.
#If the guess is smaller than that integer, the program should output Too small! and prompt the user again.
#If the guess is larger than that integer, the program should output Too large! and prompt the user again.
#If the guess is the same as that integer, the program should output Just right! and exit.

import random

def main():
    # 1. Get a valid Level
    while True:
        try:
            level = int(input("Level: "))
            if level > 0:
                break
        except ValueError:
            pass

    # 2. Generate the secret number
    secret = random.randint(1, level)

    # 3. Guessing Loop
    while True:
        try:
            guess = int(input("Guess: "))
            # Check for positive integer as per requirements
            if guess <= 0:
                continue

            # The logic checks must happen INSIDE the try block
            # or immediately after a successful conversion.
            if guess < secret:
                print("Too small!")
            elif guess > secret:
                print("Too large!")
            else:
                print("Just right!")
                break

        except ValueError:
            # If user inputs non-integer, just loop again
            pass

if __name__ == "__main__":
    main()
