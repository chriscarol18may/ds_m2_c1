import random

numbers = list(range(1, 11))   # List containing numbers 1 to 10
secret = random.choice(numbers)

while True:
    guess = int(input("Guess a number (1-10): "))

    if guess == secret:
        print("Correct!")
        break
    else:
        print("Wrong! Try again.")