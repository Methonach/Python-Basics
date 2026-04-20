#fruits = ["apple", "banana", "cherry"] 
#vegetables = ["carrot", "broccoli", "spinach"] 
#meats = ["chicken", "beef", "pork"] 
#groceries = [fruits, vegetables, meats] 




groceries = [["apple", "banana", "cherry"],
            ["carrot", "broccoli","spinach"],
            ["chicken", "beef", "pork"]]

for collection in groceries: 
    for food in collection: 
        print(food, end=" ")
    print()  # Print a newline after each collection

   