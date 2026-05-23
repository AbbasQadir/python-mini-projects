import random

magic_num = random.randint(1, 100)
attempts = 0
guess = int(input("Guess a number between 1 and 100: "))

while guess != magic_num:
    attempts += 1
    if guess < magic_num:
        print("Guess is too low")
    elif guess > magic_num:
        print("Guess is too high")
    guess = int(input("Guess again: "))

attempts += 1
print(f"Congrats you got it! It took you {attempts} attempts")