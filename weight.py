weight = float (input("Enter your weight in kg : "))
unit   = input("Kilogerams (kg) or Pounds ? (k or L) : ")

if unit == "k" :
    weight = weight * 2.20462
    unit = "Lbs"
    print (f"Your weight is {round(weight,1)} {unit}")

elif unit == "L" : 
    weight = weight / 2.20462
    unit = "kgs"
    print (f"Your weight is: {round(weight,1)} {unit}")
 
else:
    print(f"{unit} was not vialid.")
