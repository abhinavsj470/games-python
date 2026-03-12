import random
print("Welcome to the Number Guessing Game")
number=random.randint(1,100)
attempts=0
while True:
    guess=int(input("Enter a number:"))
    attempts+=1
    if guess<number:
        print("Too low")
    elif guess>number:
        print("Too high")
        attempts+=1
    else:
        print("Well done! You got it right")
        break


        
