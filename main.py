import random
import time
import validator


choices=["rock","paper","scissors"]# list of possible choices
counter=["paper","scissors","rock"]# list of counters to each choice, related by index

player_score=0
computer_score=0

def get_rounds():
    try:
        rounds=int(input("How many rounds would you like to play?"))
    except ValueError:
        print("you must enter an integer")
        get_rounds()
    else:
        return int(rounds)

def get_choice():
    try:
        choice=str(input("Select your choice: ").lower())
        if choice not in choices:
            raise ValueError
    except ValueError:
        print("please enter a valid choice")
        get_choice()
    else:
        return choice


rounds=get_rounds()

for i in range(rounds):
    print("\nRock\nPaper\nScissors")
    time.sleep(1)
    player_choice=get_choice()
    computer_choice_num=random.randint(0,2)
    computer_choice=choices[computer_choice_num]
    time.sleep(1)
    print("\ncomputer chose",computer_choice,"\n")
    time.sleep(1)
    if player_choice==computer_choice:
        print("Draw")
    elif counter.index(player_choice)==computer_choice_num:
        print("You win")
        player_score+=1
    else:
        print("You lose")
        computer_score+=1
    time.sleep(1)
    print("\nPlayer score:",player_score)
    print("Computer score:",computer_score)

time.sleep(1)
print(f"\n\nfinal scores:\n",
      f"Player: {player_score}\n",
      f"Computer: {computer_score}\n\n",)

time.sleep(1)
if player_score>computer_score:
    print("Player wins")
elif computer_score>player_score:
    print("Computer wins")
else:
    print("Draw!")