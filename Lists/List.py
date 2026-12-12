# # A list of items
# shopping = ["milk", "bread", "eggs"]
# print(shopping)

# # A list can hold any type of data
# names = ['Alice', 'Bob', 'Chantal']
# marks = [85, 90, 72, 60]
# prices = [1.5, 2.75, 3.0]
# mixed = ['Alice', 20, True, 3.5]
# empty_list = []

# letters = list('ABCDEFG')
# print(letters)

# ACCESSING ITEMS (INDEXING)
# fruits = ['apple', 'banana', 'mango', 'orange']
# print(fruits[0])
# print(fruits[2])

# # NEGATIVE INDEXING (COUNTING FROM THE END)
# print(fruits[-1])
# print(fruits[-3])

# print(fruits[10])

# # FINDING THE LENGTH
# print(f"We have {len(fruits)} fruits in the list")
# print(fruits[len(fruits) - 1])

# # SLICING (TAKING A PART OF A LIST)
# days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

# print(days[0:3])
# print(days[2:5])
# print(days[:3])
# print(days[4:])
# print(days[-2:])
# print(days[:])

# numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(numbers[::2])
# print(numbers[1::2])
# print(numbers[::-1])

# ranking = ['Eric', 'Sandra', 'Paul', 'Aline', 'Joe']
# top3 = ranking[:3]
# print(f"The top 3 students are: {top3}")

# fruits = ['apple', 'banana', 'mango']
# fruits[1] = 'kiwi'
# print(fruits)

# # REPLACING A SLICE
# numbers = [1, 2, 3, 4, 5]
# print(numbers)

# numbers[1:3] = [20, 30]
# print(numbers)

# marks = [78, 92, 65, 88]
# marks[2] = 75
# print(marks)

# cart = ['milk', 'bread']
# cart.append('eggs')
# print(cart)


# cart = ['milk', 'bread', 'eggs']

# cart.insert(1, 'sugar')
# print(cart)

# list1 = [1, 2, 3]
# list2 = [4, 5]

# list1.extend(list2)
# print(list1)

# a = [1, 2, 3]
# a.append([4, 5])

# print(a)

# b = [1, 2, 3]
# b.extend([4, 5])
# print(b)

# boys = ['Eric', 'Paul']
# girls = ['Aline', 'Sandra']

# # everyone = boys + girls
# boys.extend(girls)
# print(boys)

# fruits = ['apple', 'banana', 'mango', 'banana']
# fruits.remove('banana')
# print(fruits)

# fruits = ['apple', 'banana', 'mango']
# removed = fruits.pop(1)
# print(removed)

# print(fruits)

# numbers = [10, 20, 30, 40, 50]
# del numbers[0]
# print(numbers)

# del numbers[1:3]

# print(numbers)

# cart = ['milk', 'bread']

# cart.clear()
# print(cart)

# fruits = ['apple', 'banana', 'mango']

# print('banana' in fruits)
# print('orange' in fruits)
# print('orange' not in fruits)

# registered = ['Eric', 'Aline', 'Paul']
# name = 'Aline'

# if name in registered:
#   print("Welcome, you are registered.")
# else:
#   print("Sorry, you are not on the list.")

# fruits = ['apple', 'banana', 'mango']

# for fruit in fruits:
#   print(fruit.capitalize())

# names = ['Mupenzi', 'Janvier', 'Sonia', 'Kelia', 'Imena']

# for i, name in enumerate(names):
#   print(i, name)

# for i, name in enumerate(names, start= 1):
#   print(f"{i}. {name}")

# names = ['a', 'b', 'c', 'd', 'e']

# for i in range(len(names)):
#   print(i, names[i])

# marks = [80, 90, 70]

# total = 0

# for m in marks:
#   total = total + m
  
# print(total)

# marks = [80, 90, 70, 60]

# print(f"We have {len(marks)} items in the list")
# print(f"The max is {max(marks)} and the min is {min(marks)}")
# print(f"The sum of the marks is {sum(marks)}")

# average = sum(marks) / len(marks)
# print(average)

# grades = ['A', 'B', 'A', 'C', 'A']

# # print(grades.count('A'))

# # print(f"We have {grades.count('A')} students with an 'A' in the class.")

# print(grades.index("B"))

# numbers = [5, 2, 9, 1]

# numbers.sort()
# print(numbers)

# numbers.sort(reverse=True)
# print(numbers)

# names = ['Paul', 'Aline', 'Eric']

# names.sort()
# print(names)

# numbers = [5, 2, 9, 1]
# new = sorted(numbers)

# print(new)
# print(numbers)

# numbers = [1, 2, 3]

# here = numbers.reverse()
# print(here)

# print(numbers)

# list1 = [1, 2, 3]

# list_copy = list1.copy()

# list_copy.append(4)

# print(list1)
# print(list_copy)

# squares = []
# for n in [1, 2, 3, 4, 5]:
#   squares.append(n * n)
  
# print(squares)

# squares = [n * n for n in [1, 2, 3, 4, 5]]
# print(squares)

# numbers = [1, 2, 3, 5, 6]
# evens = [n for n in numbers if n % 2 == 0]

# print(evens)

# marks = [45, 80, 30, 65, 90]

# passed = [m for m in marks if m >= 50]
# print(passed)

# Nested lists
students = [
  ['Eric', 80, 75],
  ['Aline', 90, 85],
  ['Paul', 60, 70]
]

# print(students[1])
# print(students[1][0])
# print(students[2][2])

for row in students:
  print(row[0], "->", row[1] + row[2])