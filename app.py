import random

number = random.randint(1,10)
guess = int(input("Guess the number from 1 to 10!"))
tries = []

while guess != number:
    if guess < number:
        print("Your guess was less than the answer.")
    else:
        print("Your guess was greater than the answer.")
    tries.append(guess)
    guess = int(input("Try again!"))

print("Correct!")
for i in tries:
    print(f"You tried {i}.")