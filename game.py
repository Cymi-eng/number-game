import random

print("WELCOME TO THE NUMBER GUESSING GAME")


name = input("Enter your name: ")

print("\nChoose a difficulty level")
print("1. Easy (10 tries)")
print("2. Medium (7 tries)")
print("3. Hard (5 tries)")

choice = input("Enter 1, 2 or 3: ")

if choice == "1":
    tries = 10
elif choice == "2":
    tries = 7
elif choice == "3":
    tries = 5
else:
    print("Invalid choice. Easy mode selected.")
    tries = 10

number = random.randint(1, 100)

count = 0

while tries > 0:

    guess = int(input("Guess a number between 1 and 100: "))
    count = count + 1

    if guess == number:
        print("Congratulations!")
        print("You guessed the correct number.")
        print("Your score is", tries * 10)

        file = open("highscores.txt", "a")
        file.write(name + " - " + str(tries * 10) + "\n")
        file.close()

        break

    elif guess > number:
        print("Too High")

    else:
        print("Too Low")

    tries = tries - 1

    if tries > 0:
        print("Remaining tries:", tries)

    if count == 3:
        print("\nHint:")

        if number % 2 == 0:
            print("The number is even.")
        else:
            print("The number is odd.")

if tries == 0:
    print("\nGame Over!")
    print("The correct number was", number)

print("\nLeaderboard")

try:
    file = open("highscores.txt", "r")

    scores = []

    for line in file:
        scores.append(line.strip())

    file.close()

    for score in scores:
        print(score)

except:
    print("No scores saved yet.")

print("\nThank you for playing!")