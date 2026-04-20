# exception handling = An event that interrupts the flow of a program 
#                      (ZeroDivisionError, TypeError, ValueError.) 
#                       1. try, 2. except, 3. finally

try: 
    numerator = int(input("Enter a number to divide: "))
    denominator = int(input("Enter a number to divide by: "))
    result = numerator / denominator
    
except ZeroDivisionError:
    print("You can't divide by zero!")  
except ValueError:
    print("Invalid input. Please enter a number.")
else:    print(f"The result is: {result}")
finally:
    print("This will always execute.")



