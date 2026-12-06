import random

secret_number = random.randint(1, 100)
number_of_attempts = 0

print("Ich denke mir eine Zahl zwischen 1 und 100.")

while True:
    guess = int(input("Dein Tipp: "))
    number_of_attempts += 1

    if guess < secret_number:
        print("Zu klein.")
    elif guess > secret_number:
        print("Zu gross.")
    else:
        print(f"Richtig! Du hast {number_of_attempts} Versuche gebraucht.")
        break
