# concession stand program


menu = {

    "pizza": 3.00,
    "nachos": 4.50,
    "popcorn": 6.00,
    "fries": 2.50,
    "chips": 1.50,
    "pretzels": 3.50,
    "soda": 3.00,
    "lemonade": 4.25 }

cart = [] 
total = 0

print("Welcome to the concession stand! Here is our menu:")
for   key, value in menu.items():
    print(f"{key}: ${value:.2f}")
    print("=============================") 
while True:
    food = input("input the food you would like to order (or 'q' to finish): ").lower()
    if food == 'q':
        break
    elif  menu.get(food) is not None:
        cart.append(food)

print("==============================") 

for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print() 
print(f"Your total is: ${total:.2f}")    

