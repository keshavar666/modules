import random
playing = True
number=str(random.randint(0,9))
print("i will generate a number from 0 to 9, you have to guess it")
print("this game ends when you get one right")
while playing:
    guess=input("give me your best guess: ")
    if number==guess:
        print("you won the game")
        print("the number was",number)
        break
    else:
        print("your guess is wrong, try again")






import random
while True:
    user_action=input("enter a choice (rock, paper, scissors): ")
    possible_actions=["rock","paper","scissors"]
    computer_action=random.choice(possible_actions)
    print(f"\nYou chose {user_action}, computer chose {computer_action}.\n")
    if user_action==computer_action:
        print(f"both players selected {user_action}. it's a tie!")
    elif user_action=="rock":
        if computer_action=="scissors":
            print("rock smashes scissors! you win!")
        else:
            print("paper covers rock! you lose.")
    elif user_action=="paper":
        if computer_action=="rock":
            print("paper covers rock! you win!")
        else:
            print("scissors cuts paper! you lose.")
    elif user_action=="scissors":
        if computer_action=="paper":
            print("scissors cuts paper! you win!")
        else:
            print("rock smashes scissors! you lose.")
    else:
        print("invalid input, please choose rock, paper, or scissors.")
    play_again=input("play again? (y/n): ")
    if play_again!="y":
        break