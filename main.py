import random

def play_game():
    print("🎮 Welcome to the Number Guessing Game!")

    # Get bounds
    try:
        lower = int(input("Enter lower bound: "))
        upper = int(input("Enter upper bound: "))
    except ValueError:
        print("⚠️ Please enter valid integers for bounds.")
        return

    # Generate random number
    number = random.randint(lower, upper)

    # Difficulty selection
    difficulty = input("Choose difficulty (easy/medium/hard): ").lower()
    attempts = {"easy": 10, "medium": 5, "hard": 3}.get(difficulty, 5)

    # Game loop
    while attempts > 0:
        try:
            guess = int(input(f"Enter a number ({attempts} attempts left): "))
        except ValueError:
            print("⚠️ Invalid input! Please enter a number.")
            continue  # Do not reduce attempts

        attempts -= 1

        if guess == number:
            print("🎉 You win!")
            break
        elif guess > number:
            print("📉 Too high!")
        else:
            print("📈 Too low!")

        # Hint if very close
        if abs(guess - number) <= 3 and guess != number:
            print("🔥 Very close!")

    else:
        print(f"❌ Out of attempts! The number was {number}")

    # Replay option
    again = input("Play again? (y/n): ").lower()
    if again == "y":
        play_game()


if __name__ == "__main__":
    play_game()
