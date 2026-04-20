# Python reading files (.txt, .csv, .json)
import csv


file_path = "test.txt"

try:
    with open(file_path, "r") as file:
        content= csv.reader(file)
        content = file.read()
        print(content)

except FileNotFoundError:
    print(f"File was not found.")

except PermissionError:
    print(f"You don't have permission to read this file.")




