import random

# Guess the Number Game


print("=" * 40)
print(" WELCOME TO GUESS THE NUMBER GAME ")
print("=" * 40)

# Get username
username = input("Enter your name: ")

# Difficulty levels
print("\nChoose Difficulty:")
print("1. Easy (10 Attempts)")
print("2. Medium (7 Attempts)")
print("3. Hard (5 Attempts)")

choice = input("Enter choice (1/2/3): ")

if choice == "1":
    attempts = 10
    level = "Easy"
elif choice == "2":
    attempts = 7
    level = "Medium"
elif choice == "3":
    attempts = 5
    level = "Hard"
else:
    print("Invalid choice! Defaulting to Easy.")
    attempts = 10
    level = "Easy"

# Generate random number
secret_number = random.randint(1, 100)

wrong_guesses = 0
score = 0

print(f"\nYou selected {level} mode.")
print("I have chosen a number between 1 and 100.")
print(f"You have {attempts} attempts.\n")

while attempts > 0:

    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if guess == secret_number:
        print("\n Congratulations!")
        print(f"You guessed the number {secret_number} correctly!")

        score = attempts * 10
        print(f"Your Score: {score}")

        # Save score
        with open("highscores.txt", "a") as file:
            file.write(f"{username} - {score}\n")

        break

    elif guess > secret_number:
        print("Too High!")

    else:
        print("Too Low!")

    attempts -= 1
    wrong_guesses += 1

    if attempts > 0:
        print(f"Remaining Attempts: {attempts}")

    # Hint after 3 wrong guesses
    if wrong_guesses == 3:
        print("\n💡 HINT!")

        if secret_number % 2 == 0:
            print("- The number is EVEN.")
        else:
            print("- The number is ODD.")

        if secret_number % 5 == 0:
            print("- It is divisible by 5.")
        elif secret_number % 3 == 0:
            print("- It is divisible by 3.")
        else:
            print("- It is not divisible by 3 or 5.")

        print()

# Game Over
if attempts == 0:
    print("\n Game Over!")
    print(f"The correct number was {secret_number}.")

print("\nThanks for playing!")

# -------------------------------
# Leaderboard
# -------------------------------

print("\n========== LEADERBOARD ==========")

try:
    scores = []

    with open("highscores.txt", "r") as file:
        for line in file:
            name, score = line.strip().split(" - ")
            scores.append((name, int(score)))

    scores.sort(key=lambda x: x[1], reverse=True)

    for i, (name, score) in enumerate(scores[:10], start=1):
        print(f"{i}. {name:<15} {score}")

except FileNotFoundError:
    print("No high scores yet.")

print("=================================")