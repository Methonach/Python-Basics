# Python writing files (.txt, .csv, .json) 

txt_file_path = "I  like pizza "

file_path = "test.txt"

with open(file_path, "w") as file:
    file.write(txt_file_path)
    print(f"File '{file_path}' has been created and written to.")

# =================================================

import json

employees = [["name", "age", "department"],
             ["Alice", 30, "HR"],
             ["Bob", 25, "IT"],
             ["Charlie", 35, "Finance"]]
file_path = "employees.json"

try: 
    with open(file_path, "w", newline="" ) as file:
        writer = json.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"File '{file_path}' has been created and written to.")
except FileExistsError:
    print(f"File '{file_path}' already exists.")

 

