# decorators  = A function  that  extends the behavior of another function
#               w/o moodifying the base function 
#               Pass the base function as an argument to the decorator to the decorator 
#               @add_sprinkles
#               get_ice_cream("vanilla")


def add_sprinkles(func):
    def wrapper(*args, **kwargs):
       print("Adding sprinkles")
       func(*args, **kwargs)
    return wrapper

def add_fudge(func):
    def wrapper(*args, **kwargs):
       print("Adding fudge sauce ")
       func(*args, **kwargs)
    return wrapper

@add_sprinkles
@add_fudge
def get_ice_cream (flavor):
        print(f"Here is your {flavor} ice cream")
 


get_ice_cream("vanilla")