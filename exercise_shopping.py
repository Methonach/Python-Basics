item = input ("what item would you like to buy ?:")
price = float (input("What is the price? :"))
quantity = int (input("hoow many would you like : "))

total = price * quantity 

print(f"you hove bought {quantity} x {item}/s")
print(f"you total is : ${total}")
