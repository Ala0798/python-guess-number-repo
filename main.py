
import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

# Count the number of attempts
attempts = 0

# Ask the user to guess the number
while True:
    guess = int(input("Ghiceste numarul  (1-100): "))
    attempts += 1

    if guess > secret_number:
        print("Prea mare! Incearca din nou.")

    elif guess < secret_number:
        print("Prea mic! Incearca din nou.")

    else:
        print("Felicitari! Ai ghicit numarul!")
        print(f"Numarul de incercari: {attempts}")
        break
