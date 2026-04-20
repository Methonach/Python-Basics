#hangman in Python 


# from wordslist import words 
from wordslist import words
import random 

words = ("apple", "orange","banana","pineapple")

hangman_art = { 0: (" ",
                    " ",
                    " "),
               1:(  " o ",
                    " ",
                    " "),
               2:(" O ",
                    " ",
                    " "),
               3:(" O ",
                    " ",
                    " "),
               4:(" O ",
                    " ",
                    " "),
               5:(  " O ",
                    "/\\ ",
                    "/\\ "),
               6:(  " O ",
                    "/\\ ",
                    "/ \\")}
# for line in hangman_art[6]:
#     print(line)


def display_man(worng_guesses):
    print("===========================================")
    for line in hangman_art[worng_guesses]:
        print(line)
        print("======================================")
def display_hint(hint):
    print("".join(hint))

def display_answer(answer):
    print(" ".join(answer))

def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    worng_guesses = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        display_man(worng_guesses)
        display_hint(hint)
        # display_answer(answer)
        guess = input("Enter a letter: ").lower()

        if len (guess) !=1 or not guess.isalpha():
            print("Invalid input")
            continue
        
        if guess in guessed_letters:
            print(f"{guess} is already guessed")
            continue 
        guessed_letters.add(guess)


        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            worng_guesses += 1

        if "_" not in hint:
            display_man(worng_guesses)
            display_answer(answer)
            print("You Win!")
            is_running = False

        elif worng_guesses >= len(hangman_art) -1 :
            display_man(worng_guesses)
            display_answer(answer)
            print("You Lose!")
            is_running = False
 
if __name__ == "__main__":
    main()
    