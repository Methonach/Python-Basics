# Python  Slot Machine

import random

def spi_row():
     
    symbols = ['🥙','🎏','🍔', '😢', '🦬', '🦄', '😊', '🥞']
   
    return [random.choice(symbols) for _ in range(3)] 
   
    
def print_row(row):
    print(" ".join(row))
def get_payout(row, bet):

    if row[0] == row[1] == row[2]:
        if row [0] == '🥙':
            return bet * 3 
        elif row[0] == '🦄':
            return bet * 4
        elif row[0] == '🍔':
            return bet * 2
        elif row[0] == '🥗':
            return bet * 3
    return 0     

    
def main():
    balance = 100
    print("==============================")
    print("Welcome to python slots")
    print("symbols: 🥚🥞🥯🥚🍔🧂🧂🥯🥨🥗🥙🥙")
    print("==============================")

    while balance > 0: 
        print(f"Current balance ${balance}: ")

        bet = input("Place balance:")

        if not bet.isdigit():
            print("Please enter a vaild number")
            continue
        bet = int(bet)

        if bet > balance:
            print("Insufficient funds")
            continue
        if bet <= 0:
            print("Bet must be greater then 0")
            continue
        balance -= bet
        row = spi_row()
        print(row)
        print("Heloo....\n")

        print_row(row)

        payout = get_payout(row, bet) 

        if payout > 0 :
            print(f"You won $ {payout}")

        else:
            print("Sorry you lost this round")

        balance += payout
        play_again = input("Do you want play again? Y/N")

        if play_again != 'Y':
            break
    print("====================================================")
    print(f"Game over! You Final balnce is $ {balance}")
    print("====================================================")

if __name__ == '__main__':
    main()
