#  multiple inheritance = inherit from more than one parent class
#                          C(A,B)
# multiple inheritance  = inherit from a parent which inherits from another parent 
#                         C(B) <--B(A) <--A 

class Prey :
    def flee(self):
        print("This animal is fleeing")
class Predator:
    def hunt(self):
        print("This animal is Hunting")
        
class Rabbit(Prey):
    pass    
class Hawk (Predator,Prey):
    pass
class Fish (Prey):
    pass


rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

hawk.flee()



