# multithreading  = Used to perform multiple tasks concurrently (multithreading )
#                   Good for I/O bound tasks like reading files or fetching data from APIs
#                   threading. Thread(target=my_function)

import threading

import time

def wald_dog(first):
     time.sleep(3)
     print(f"You finish walking the dog {first}")

def take_out_trash():
    time.sleep(2) 
    print("You finish taking out the trash")

def get_mail():
    
    time.sleep(1)
    print("You finish getting the mail")

chore1 = threading.Thread(target=wald_dog, args=("Spot" ,))
chore1.start()
chore2 = threading.Thread(target=take_out_trash)   
chore2.start()
chore3 = threading.Thread(target=get_mail)
chore3.start()


chore1.join()
chore2.join()
chore3.join()


print ("You finish your chores!")


