#class variables = Shared among all instances for a class
#                   Deefined outside the constructor allow you to share data among all objects create from.the class


# class Car:
#     wheels = 4

#     def __init__(self, model, year ):
#         self.module = model
#         self.year = year


class Student :

    class_year = 20299
    num_students = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.num_students +=1

student1 = Student("Spongebob", 30)
student2 = Student("Partrick", 35)
student3 = Student("Have nice  Day ", 90)
student4 = Student("Enjoy Day",82)

print(f"My Graduating class of {Student.class_year} has {Student.num_students} students")
        
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)
