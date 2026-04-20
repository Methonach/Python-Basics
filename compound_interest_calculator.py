# python compound interest calculator

principal = 0 
rate = 0
time = 0

while principal <= 0:
    principal = float(input("Enter the principal amount: "))
    if principal <= 0:
        print("Principal must be greater than 0")

print (principal)


while rate <= 0:
    rate = float(input("Enter the interest rate: "))
    if rate <= 0:
        print("Interest rate must be greater than 0")

print (rate)


while time <= 0:
    time = int(input("Enter the time in years: "))
    if time <= 0:
        print("Time must be greater than 0")

print (time)

amount = principal * pow((1 + rate/100), time)
print(f"Your balance after {time} years is ${amount:.2f}")