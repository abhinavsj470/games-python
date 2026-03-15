import random
choices=["rock","paper","scissors"]
print("Welcome to a game of Rock,Paper and Scissors")
user=input("Enter rock, paper or scissors:").lower()
computer=random.choice(choices)
print("Computer chose:",computer)
if user==computer:
    print("Its a tie!")
elif (user=="rock" and computer=="scissors" ) or (user=="paper" and computer=="rock") or (user=="scissors" and computer=="paper"):
    print("You win!")
else:
    print("Computer wins!")
