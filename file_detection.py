#  Python file detection  = 


import os 

file_path = "test.txt"


if os.path.isfile(file_path):
    print(f"{file_path} exists.")
else:
    print(f"{file_path} does not exist.")

