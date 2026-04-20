# return = statement used to end a function and send a back to the caller. 

# def add(x, y):
#     z= x + y
#     return z
# def subtract(x, y):
#     z = x - y
#     return z
# def multiply(x, y):
#     z = x * y
#     return z
# def divide(x, y):
#     z = x / y
#     return z
# print(add(5, 3))
# print(subtract(5, 3))   
# print(multiply(5, 3))


def create_name(first_name, last_name):
    first_name = first_name.capitalize()
    last_name = last_name.capitalize()
    return first_name + " " + last_name

full_name = create_name("john", "doe")
print(full_name) 



