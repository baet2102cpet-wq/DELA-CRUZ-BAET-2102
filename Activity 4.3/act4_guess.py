#JOHN BRIAN DELA CRUZ
#BAET 2102
#GUESSING GAME

answer = 27
attempts = 0

guess = None
while guess != answer:
    guess = int(input("Guess: "))
    attempts += 1

    if guess < answer:
        print("Too low")
    elif guess > answer:
        print("Too high")
    else:
        print("Correct! You got it in", attempts, "tries.")
