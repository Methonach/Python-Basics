num = 5 
a = 6 
b = 7 
temperature = 30
user_role = "admin"

#max_num = a if a > b else b
#min_num = a if a < b else b

#status = "Even" if num % 2 == 0 else "child"
access = "full access" if user_role == "admin" else "limited access"

print(access)
