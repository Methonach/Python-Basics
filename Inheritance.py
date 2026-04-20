# Inheritance = Allwos a class to inherit attributes and  methods from another class
#               Helps with code reusability and extensibility class child (Parent)

# class Father:
#     height = 182
#     color = "pink"
# class Son(Father):
#     pass

class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating")
    def sleep(self):
        print(f"{self.name} is asleep")
    
class Dog(Animal) :
    def speak(self):
        print("WoOF")

class Cat(Animal):
    def speak(self):
        print("MEOW!")
    

class Mouse(Animal):
   def speak(self):
        print("SQUEEK!")


dog = Dog("Scooby")
cat = Cat("kaka")
mouse = Mouse("yuta")

mouse.sleep()

