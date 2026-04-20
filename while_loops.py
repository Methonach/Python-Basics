# format spcifiers = {value:flags} format a value based on what flags are inserted 
    #. (number)f = round to that many decimal places(fixed point) 
    #. (number)e = allocate that many spaces 
    # :03 = allocate and zero pad that many spaces
    # :< = left justify
    # :> = right justify
    # :^ = center justify
    # :+ = use a plus sign to indicate positive values
    # :=  = place the sign to the left most position
    # :   = insert sign to left most position
    # :,   = comma separator 

# price1 = 30000000.14159
# price2  =  -9870.65
# price3 = 1200.34

# print(f"Price 1: ${price1:.2f}")
# print(f"Price 2: ${price2:+,.2f}")    
# print(f"Price 3: ${price3:+,.2f}")
# ------------------------------------

# while loops = execute some code WHILE some condition remains true


# name = input("Enter your name: ")
 
# while  name == "":
#     print("You did not enter your name")
#     name = input("Enter your name: ")


# print(f"Hello {name}")


# =============================

# age = int(input("Enter your age: "))

# while age < 0: 
#     print ("age can't be negative")
#     age = int(input("Enter your age: "))

#     print(f"You are {age} years old") 


num = int(input("Enter a number: "))

while num <1 or num > 10:
    print(f"{num} is not between 1 and 10")
    num = int(input("Enter a number: "))    
print(f"You entered {num}")
 