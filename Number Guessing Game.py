import random

play_again="yes"

while play_again=="yes":
    x=random.randint(1,10)
    y=0

    print("Lets Play Number Guessing Game")
    print("Let me guess a number between 1 to 10")
    print("You try to guess and figure it out")

    while y!=x:
        text=input("Take a guess - ")
        y=int(text)
        if y<x:
            print("On the lower side, Try again!")
        elif y>x:
            print("On the higher end, Try again!")
        else:
            print("You Won!")

    z=input("Do you want to play again (Yes/No): ")
    play_again=z.lower()

print("Thanks for playing")

