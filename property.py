# @property  = Ducorator used to define a method as a property. It allows us to accessed like an attribute )
#              Benefit: Add  additional logic when read, write, or delete an attribute 
#              Give you getter, setter, and deleter methods.

class Rectangle: 
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # -------- WIDTH --------
    @property
    def width(self):
        return f"{self._width} cm"

    @width.setter
    def width(self, value):
        if value > 0:
            self._width = value
        else: 
            print("Width must be positive")

    # -------- HEIGHT --------
    @property
    def height(self):
        return f"{self._height:.1f} cm"

    @height.setter
    def height(self, value):
        if value > 0:
            self._height = value
        else: 
            print("Height must be positive")


rectangle = Rectangle(10, 5)

print(rectangle.width)   # 10 cm
print(rectangle.height)  # 5.0 cm

