import random 


options = ["rock", "paper", "scissors"] 
player = None 
computer = random.choice(options)

while ruunning := True:
    player = None 
    computer = random.choice(options) 

    while player not in options:
        player = input("Enter your choice (rock, paper, scissors): ").lower()


    print(f"You chose: {player}")
    print(f"Computer chose: {computer}")

    if player == computer: 
        print("It's a tie!") 
    elif player == "rock" and computer == "scissors":
        print("You win! Rock crushes scissors.")
    elif player == "paper" and computer == "rock":
        print("You win! Paper covers rock.")
    elif player == "scissors" and computer == "paper":
        print("You win! Scissors cuts paper.")
    else: 
        print("You lose! Better luck next time.")    

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing! Goodbye.")
        break
   