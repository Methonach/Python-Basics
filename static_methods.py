# Static methods = A method that belong to a class rather that any object from that class (instance)
#                  Usually used for genceral utility functions
# Instance methods = Best for operations on instances of the class(objects)
# Static methods = Best for utility functions that do  not access to class date

class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position

    def get_info(self):
        return f"{self.name} = {self.position}"
    
    @staticmethod
    def is_valid_position(position):
        valid_postition = ["Manager", "Cashier", "Cook", "Janitor"]  
        return position in valid_postition
    
employee1 = Employee("Kary", "jain")
employee2 = Employee("Kaya", "joak")
employee3 = Employee("Kykaa", "jafn")



print(Employee.is_valid_position("Rocket Scienrisr"))
print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())

