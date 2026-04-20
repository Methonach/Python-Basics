# Class methods = Allow operations related to the class itseif
#                 Take(cls) as the first parameter, which represents the class itseif.

class Student: 

    count =0
    total_gpa = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa 
        Student.count += 1
        Student.total_gpa += gpa

    #instance Method

    def get_info(self):
        return (f"{self.name} {self.count}")

    @classmethod 
    def get_count(cls):
        return (f"Total # of Students: {cls.count}")

    @classmethod
    def get_average_gpa(cls):
        if cls.count == 0:
            return 0
        else:
            return (f"Average GPA: {cls.total_gpa / cls.count}")

student1 = Student("Spoakk",3.2)
student2 = Student("poiaf",2.6)
student3 = Student("Spala",5.8)

print (Student.get_count())

