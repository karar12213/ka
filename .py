import random


def play_game(min_val=1, max_val=10, max_attempts=5):
    secret_number = random.randint(min_val, max_val)
    attempts = 0

    while attempts < max_attempts:
        try:
            guess = int(input(f"Guess a number ({min_val}-{max_val}). Attempts left: {max_attempts - attempts}: "))
        except ValueError:
            print("Invalid input — please enter an integer.")
            continue
        except (KeyboardInterrupt, EOFError):
            print("\nGame interrupted. Goodbye!")
            return False

        if guess < min_val or guess > max_val:
            print(f"Please guess a number between {min_val} and {max_val}.")
            continue

        attempts += 1

        if guess == secret_number:
            print(f"You guessed the number in {attempts} attempt{'s' if attempts != 1 else ''}! 🎉")
            return True
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

    print(f"You have reached the limit. The secret number was {secret_number}.")
    return False


def main():
    play_game()


if __name__ == "__main__":
    main()
