# if_name_ == _main_ : (this script can be imported OR run standalone )
#                     Functions and classes in this module can be reused
#                     without the min block of code executing

# ex.library  = import library  for functionality when running library directly, display a help page 

# from if_name1 import *


# print(__name__)

def favorite_food(food):
    print(f"Your favorite food is {food}")

def main():
    print("This is a script1")
    favorite_food("pizza")
    print("Good Bye")

if __name__ == '__main__':
    main()

