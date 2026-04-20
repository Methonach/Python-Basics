class Car:
    def __init__(self, models, year, color, for_sale):
        self.model = models
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def drive(self):
        print(f"You drive the {self.model}")
    
    def stop(self):
        print(f"You Stop the {self.model}")
    def describe(self):
        print(f"{self.year} {self.color} {self.model}")

