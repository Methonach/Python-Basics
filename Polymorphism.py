# Polymorphism = Greak word that meas to "Habve many forms facesn "  poly = many | Morphe = From | Morhe = From 

# Tow ways to achieve polymorphism 
#  1.Inheritance = An object could be treated of the same type as a parent class 
#  2."Duck typing" = object must have nacessary attributes/ methods
# 

from abc import ABC, abstractmethod

class Shope: 
    @abstractmethod
    def area(self):
        pass

class Circle(Shope):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius **2

class Square(Shope):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side **2
    
class Triangle(Shope):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    def area(self):
        return self.base * self.height * 0.5
    
class Pizza(Circle): 
    
    def __init__(self, topping, raddius):
        super().__init__(raddius)
        self.topping = topping 
         
shapes = [Circle(4), Square(5), Triangle(6,7), Pizza("pepperoni",15)]

for shape in shapes:
    print(f"{shape.area()}cm2")















