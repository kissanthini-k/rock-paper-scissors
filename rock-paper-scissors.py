import random
print("### Let's play Rock, Paper, Scissors ###")
rock = 0
paper = 1
scissors = 2
play = [rock, paper, scissors]
key = ["rock", "paper", "scissors"]
user_choice = int(input("Enter your choice(0 for rock, 1 for paper, 2 for scissors): "))
if user_choice not in [0, 1, 2]:
    print("Invalid input. Try again.")
else:
    computer_choice = random.choice(play)
    print("Your choice: ", key[user_choice])
    print("Computer's choice: ", key[computer_choice])
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == rock and computer_choice == scissors) or (user_choice == paper and computer_choice == rock) or (user_choice == scissors and computer_choice == paper):
        print("You win :)")
    else:
        print("You lose :(")
    