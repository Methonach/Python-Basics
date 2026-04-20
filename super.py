# super()  = Function Used in a child  class to call methods from a parent class (superclass).
#           Allwos you to extend the fuctionality of the inherited methods


class Shape:
    def __init__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled

    def describe(self):
        print(f"{self.color} and {'filled' if self.is_filled else 'not filled'} ")

class Circle(Shape):
    def __init__(self, color, is_filled, redius):
        super().__init__(color, is_filled)
        self.redius = redius
    
    def describe(self):
        print(f"It is a circle with an area of {3.14 * self.redius * self.redius} cm2")
        super().describe()

class Square(Shape) :
    def __init__(self, color, is_filled, width):
        super().__init__(color, is_filled)
        self.width = width

    def describe(self):
        print(f"It is a circle with an area of { self.width * self.width} cm2")
        super().describe()

class Triangle(Shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color, is_filled)
        self.width = width
        self.height = height

    def describe(self):
        print(f"It is a circle with an area of { self.width * self.height / 2} cm2")
        super().describe()


circle =Circle(color="Red", is_filled=True, redius=5)
square = Square(color="blue", is_filled=False, width=6)
triangle = Triangle(color="Yellow", is_filled=True, width=7, height=8)

triangle.describe()

