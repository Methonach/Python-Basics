# shopping cart program

foods = [] 
print = [] 
total = 0 
while True: 
    food = input("Enter a food to buy (or 'q' to quit):") 
    if food.lower() == "q": 
        break 
    else:
        price = float(input(f"Enter the price of a {food}:  $")) 
        foods.append(food) 
        print.append(price) 
       # total += price

print("============== Your Shopping Cart ==============")

for food in foods: 
    print(food, end=" ")  

for price in print: 
    total += price 
print(f"\nTotal: ${total:.2f}")    