print("Guess a secret_number\n")
#To guess a sercret_number ranging between 0 and 20

secret_number = 7
attempts = 0
print("Guess a number between 0 and 20!")

while True:
    guess =int(input("Enter your guess: "))
    attempts += 1

    if guess < secret_number:
            print("Too low! Try again.")

    elif guess > secret_number:
          print("Too high! Try again.")
    else:
          print(f"congratulations! You guessed correct in {attempts} attempts.")
          break