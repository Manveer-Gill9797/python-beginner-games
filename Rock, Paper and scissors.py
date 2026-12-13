import random

while True:
    randomly_pick=random.choice(["stone","paper","scissors"])
    print("Now you choose")

    record_player_input=input("stone, paper or scissors: ")
    print("Computer choosed: ", randomly_pick)

    if randomly_pick==record_player_input:
        print("It's a tie")
    elif (randomly_pick=="scissors" and record_player_input=="stone")or(randomly_pick=="stone" and record_player_input=="paper")or(randomly_pick=="paper" and record_player_input=="scissors"):
        print("You Won")
    else:
        print("You Lost")

    y=input("Do you continue to play another game? (Yes/No)")
    z=y.lower()

    if z=="yes":
        continue
    else:
        break
