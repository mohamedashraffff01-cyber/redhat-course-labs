import random

number = random.randint(1, 100)
valid = 0
invalid = 0

while True:
    guess_text = input("Enter a number (1-100): ")

    if not guess_text.isdigit():
        print("Invalid input!")
        invalid += 1
        continue

    guess = int(guess_text)

    if guess < 1 or guess > 100:
        print("Out of range (1-100)!")
        invalid += 1
        continue

    valid += 1

    if guess > number:
        print("Too high")
    elif guess < number:
        print("Too low")
    else:
        print("You win!")
        break

print("Valid guesses:", valid)
print("Invalid guesses:", invalid)