# Validate user input for exercise 
# 1. user name is no more than 12 characters 
# 2. user name must not contain spaces
# 3. user name must not be digits


user_name = input("Enter your name: ")

user_name.find("")

if len(user_name) > 12:
    print("Name must be no more than 12 characters.")
elif not user_name.find("") == -1:
    print("Your username can't contain spaces.")
elif not user_name.isalpha():
    print("Your user name can't contain numbers.") 

else:
    print(f"welcome {user_name}!")






