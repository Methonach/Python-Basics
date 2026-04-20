# python  number guessing game  

import random 

lowest_num  = 1 
highest_num = 100 
anwer = random.randint(lowest_num, highest_num) 
guesses = 0 
is_running = True 

print("Welcome to the number guessing game! ") 
print(f"I'm thinking of a number between {lowest_num} and {highest_num}. Can you guess it? ")



while is_running:
    try:
        guess = int(input("Enter your guess: "))
        guesses += 1 

        if guess < anwer:
            print("Too low! Try again. ")
        elif guess > anwer:
            print("Too high! Try again. ")
        else:
            print(f"Congratulations! You've guessed the number {anwer} in {guesses} guesses! ")
            is_running = False 
    except ValueError:
        print("Invalid input. Please enter a valid integer. ")