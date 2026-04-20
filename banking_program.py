# Python Banking program

def show_balance(balance):
    print("*****************************************************")
    print(f"Your balanc is $ {balance:2f}")
def deposit():
    amount = float(input("Enter an amoun to be deposited: "))
    if amount <0 :
        print("That's not a valid amoun")
        return 0
    else:
        return amount
    
def withdraw(balance):
    amount = float(input("Enter amount to be withdraw: "))

    if amount > balance: 
        print("Insufficient funds")
        return 0
    elif amount < 0 :
        print("Amount must be greater than 0")
        return 0
    else:
        return amount
def main():
    balance = 0 
    is_running = True 

    while is_running: 
        print("\n*****************************************************")
        print("Banking Program")
        print("*****************************************************")
        print("1.show Balance ") 
        print("2. Deposit")
        print("3. withdraw")
        print("4. exit")
        print("*****************************************************")
    
        choice = input("Enter your choice(1-4):")

    if choice == '1':
        show_balance(balance)
    elif choice == '2':
        balance += deposit()
    elif choice == '3':
       balance -= withdraw(balance)
    elif choice == '4':
        
        is_running = False
    else:
        print("================================================")
        print("That is not a valid choice")
        print("================================================")
    
    print("================================================")    
    print("Thank you! have a nice day")
    print("================================================")

if __name__ == '__main__':
    main()