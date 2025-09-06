import random

def number_guessing_game():
    print("🎯 Welcome to the Number Guessing Game!")
    print("I have picked a number between 1 and 100.")
    print("Try to guess it in as few attempts as possible.\n")

    # Computer picks a random number
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.\n")
            elif guess > secret_number:
                print("Too high! Try again.\n")
            else:
                print(f"🎉 Congratulations! You guessed it in {attempts} attempts.")
                break
        except ValueError:
            print("❌ Please enter a valid number.")

# Run the game
if __name__ == "__main__":
    number_guessing_game()



    



