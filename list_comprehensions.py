# list comprehensions = A concise way to create list i python compact and easier to read than tranditinaol loops 
#                       [expression for value in iterable if condition]


# doubles = []

# for x in range(1,11):
#     doubles.append(x+2) 

# print(doubles)

#============================================

# doubles= [ x * 2 for x in range(1,10)]
# triples = [y * 3 for y in range(1,11)]
# squares = [z* z for z in range(1,11)]

# print(squares)


#==========================================

# fruits = ["apple", "orange", "banana", "cocount"]

# fruits = [ fruit.upper() for fruit in fruits  ]

# print(fruits)

#==========================================

# numbers = [1,2,3, -4, 5, -6, 8, -7]

# postive_nums = [num  for num in numbers if num >= 0 ]
# negative_nums = [num  for num in numbers if num <= 0 ]

# even_nums = [num for num in numbers if num % 2 == 0]
# odd_nums = [num for num in numbers if num % 2 == 1]

# print(odd_nums)


#==========================================

grades = [85, 42, 67, 98, 55, 90, 60]


passing_grades = [grade for grade in grades if grade <= 50]

print(passing_grades)

