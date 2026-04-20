#python object = A "bundle" of related attributes (variables) and methods (functions)
#               ex. phone, cup, book
#               You need a "class" to create many objects 
# 
# class = (blueprint) used to design the structure and layout of ann object

from car import Car


car1 = Car("Mustang",2034, "red", False)
car2 = Car("Coecette", 2001, "blue", True)
car3 = Car("Bro", 3201, "Yellow", True)

car2.drive()
car2.stop()
car2.describe()
