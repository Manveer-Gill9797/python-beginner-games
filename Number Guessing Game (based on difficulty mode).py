import random

print("Try to guess a number between some ranges according to the difficulty level and match it against computer")

while True:
    x=input("Pick the difficulty mode [Easy,Medium or Hard]")
    mode=x.lower()

    if mode=="easy":
        generate=random.randint(1,10)
        choose=0
        while choose!=generate:
            text=input("Choose a number from 1 to 10")
            choose=int(text)
            if choose<generate:
                print("On the lower side, Try again!")
            elif choose>generate:
                print("On the higher end, Try again!")
            else:
                print("You Won!")
            
        z=input("Do you want to play again (Yes/No): ")
        play_again=z.lower()

        if play_again=="yes":
            continue
        else:
            break

    elif mode=="medium":
        generate1=random.randint(1,50)
        choose1=0
        while choose1!=generate1:
            text1=input("Choose a number from 1 to 50")
            choose1=int(text1)
            if choose1<generate1:
                print("On the lower side, Try again!")
            elif choose1>generate1:
                print("On the higher end, Try again!")
            else:
                print("You Won!")
            
        z1=input("Do you want to play again (Yes/No): ")
        play_again1=z1.lower()

        if play_again1=="yes":
            continue
        else:
            break

        
    else:
        generate2=random.randint(1,100)
        choose2=0
        while choose2!=generate2:
            text2=input("Choose a number from 1 to 100")
            choose2=int(text2)
            if choose2<generate2:
                print("On the lower side, Try again!")
            elif choose2>generate2:
                print("On the higher end, Try again!")
            else:
                print("You Won!")
            
        z2=input("Do you want to play again (Yes/No): ")
        play_again2=z2.lower()

        if play_again2=="yes":
            continue
        else:
            break

print("Thanks for playing!!!")

