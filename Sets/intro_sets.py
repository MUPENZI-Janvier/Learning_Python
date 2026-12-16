# # A set
# fruits = {'apple', 'banana', 'mango'}
# print(fruits)

# numbers = set([1, 2, 3])
# print(numbers)

# # an empty set
# sett = set()


# # DISAPPEARING OF DUPLICATES
# students = {'Alice', 'Bob', 'Alice', 'Eric', 'Bob'}
# print(students)

# # REMOVING DUPLICATES FROM A LIST
# marks = [70, 85, 70, 70, 85, 60]
# unique_marks = set(marks)

# print(unique_marks)

# list_marks = list(unique_marks)
# list_marks.sort()

# print(list_marks)

# # CHECKING LENGTH AND MEMBERSHIP
# fruits = {'apple', 'banana', 'mango'}

# print(f"We have {len(fruits)} fruits")

# print('apple' in fruits)
# print('grape' in fruits)

# fruits = {'apple', 'banana'}
# fruits.add('mango')
# print(fruits)

# fruits.add('apple')
# print(fruits)

# fruits.update(['orange', 'grape'])
# print(fruits)

# # REMOVING ITEMS
# fruits = {'apple', 'banana', 'mango'}

# fruits.remove('banana')
# print(fruits)

# fruits.discard('grape')
# print(fruits)

# # LOOPING THROUGH A SET
# fruits = {'apple', 'banana', 'mango'}

# for fruit in fruits:
#   print(fruit)

# # SET OPERATIONS
# sql_class = {'Alice', 'Bob', 'Eric', 'Grace'}
# python_class = {'Bob', 'Grace', 'David', 'Fiona'}

# # Union: Everyone in either class
# print(sql_class | python_class)

# # Intersection: Student in BOTH classes
# print("Students in both class are: ", sql_class & python_class)

# # Difference: in sql but not in pyothon
# print("Students doing SQL but not PYTHON: ", sql_class - python_class)
# print('Students doing PYTHON but not SQL: ', python_class - sql_class)

# # Symmetric difference: in one class only, not both
# print(sql_class ^ python_class)

# # COMPARING SETS
# a = {1, 2}
# b = {1, 2, 3, 4}

# print(a.issubset(b))
# print(b.issuperset(a))
# print(a.isdisjoint({5, 6}))

# # SET COMPREHENSION (Short form)
# squares = {x * x for x in [1, 2, 2, 3, 4, 5]}
# print(squares)

# Network example (connecting to your field)
devices_monday = {'192.168.1.1', '192.168.1.5', '192.168.1.9'}
devices_tuesday = {'192.168.1.1', '192.168.1.9', '192.168.1.20'}

print("Absent on Tuesday:", devices_monday - devices_tuesday)
print("Attended on both days:", devices_tuesday & devices_monday)
print("Attended Tuesday but not Monday:", devices_tuesday - devices_monday)








