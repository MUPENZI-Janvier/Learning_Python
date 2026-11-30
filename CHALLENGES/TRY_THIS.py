# # A list of five favorite foods
# foods = ["Pizza", "Tacos", "Sushi", "Pasta", "Salad"]
# print(foods)

# # Replacing the third item with a new food
# foods[2] = "Agatogo"
# print(foods)

# # Add another item to the end of the list
# foods.append("Mupenzi")
# print(foods)

# # Printing the first and the last item in the list
# print(foods[0])
# print(foods[-1])

# # The list of number
# numbers = [12, 45, 7, 23, 56, 89]

# # Calculation of sum
# total_sum = sum(numbers)
# print(f"The total sum is: {total_sum}")

# # Calculating the arithmetic average

# arithmetic_avg = total_sum / len(numbers)
# print(f"The arithmetic average is: {round(arithmetic_avg, 2)}")

# The list of numbers
# numbers = [1, 4, 7, 10, 13, 13, 16, 19, 22]
# # even_numbers = []
# # odd_numbers = []

# # for number in numbers:
# #   if number % 2 == 0:
# #     even_numbers.append(number)
# #   else:
# #     odd_numbers.append(number)
    
    
# # print(even_numbers)
# # print(odd_numbers)

# even_numbers = [even for even in numbers if numbers % 2 == 0]
# print(even_numbers)

# new_list = [what_to_keep for item in old_list if condition]

# numbers = [1, 4, 7, 10, 13, 16, 19, 22]

# even_numbers = [number for number in numbers if number % 2 == 0]
# print(even_numbers)

# odd_numbers = [odd for odd in numbers if odd % 2 != 0]
# print("\nOdd number are:")
# print(odd_numbers)

# small_numbers = [1, 2, 3]
# print("\nOriginal list:")
# print(small_numbers)

# double_number = [number * 2 for number in small_numbers]

# print("\nDoubled numbers:")
# print(double_number)

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]

# print("\nOriginal list:")
# print(numbers)

# square_number = [num ** 2 for num in numbers]

# print("\nSquare numbers:")
# print(square_number)

# greetings = ["hello", "muraho", "welcome", "python", "hola"]

# upper_case = [word.upper() for word in greetings]

# print("\nWords in upper case:")
# print(upper_case)

# words = ['cat', 'elephant', 'dog', 'giraffe', 'lion', 'ant']

# short_words = [word for word in words if len(word) <= 4]

# print("\nWord is with 4 or less letters:")
# print(short_words)


# names = ['Alice', 'Bob', 'Charlie', 'Diana']

# initials = [name[-1] for name in names]
# print(initials)

# marks = [67, 78, 90, 98, 55, 88, 11, 22, 45, 67, 80]

# decision = ["Pass" if mark >= 50 else "Fail" for mark in marks]

# print(decision)

# fruits = ['apple', 'banana', 'apple', 'orange', 'banana', 'grape']

# unique_fruits = list(set(fruits))
# print(unique_fruits)


# for fruit in fruits:
#   if fruit not in unique_fruits:
#     unique_fruits.append(fruit)
    
# print(unique_fruits)


# print("\nOriginal list of fruits:")
# print(fruits)

# unique_fruits = list(dict.fromkeys(fruits))

# print("\nUnique list of fruits:")
# print(unique_fruits)


# cities = ['Kigali', 'Nairobi', 'Kigali', 'Kampala', 'Dodoma', 'Nairobi']


# unique_cities = list(dict.fromkeys(cities))
# print(f"Unique cities are: {unique_cities}")


# # Using set
# unique_cities = list(set(cities))
# print(unique_cities)

# # Using for loops
# unique_cities = []
# for city in cities:
#   if city not in unique_cities:
#     unique_cities.append(city)

# print(unique_cities)

# #1. Guest list checker
# vip_guests = ['Keza', 'Hirwa', 'Mutoni', 'Gisa']

# if 'Amahoro' in vip_guests:
#   print("Welcome to the VIP lounge!")
# else:
#   print("Sorry, you are on the general admission list.")
    
    
# #2. Temperature categorizer
# temperatures = [14, 15, 31, 22, 29, 27, 18]

# for temp in temperatures:
#   if temp < 18:
#     print(f"{temp}: Cold")
#   elif 18 <= temp <= 26:
#     print(f"{temp}: Pleasant")
#   else:
#     print(f"{temp}: Hot")

# #3. Safe item remober
# cart = ['Apples', 'Bread', 'Eggs', 'Cheese']

# item_to_remove = 'Eggs'

# if item_to_remove in cart:
#   cart.remove(item_to_remove)
#   print(f"Updated cart: {cart}")
# else:
#   print("Item not found in cart")

# numbers = [1, 2, 4, -6, -6, -9, 5, 4, 0, 0, 0, -8, 9, -9, 0]

# # Start all counters at 0 before the loop
# positive_count = 0
# negative_count = 0
# zero_count = 0

# # Check each number and update teh matching count
# for num in numbers:
#   if num > 0:
#     positive_count += 1
#   elif num < 0:
#     negative_count += 1
#   else:
#     zero_count += 1
    
# print(f"Postive: {positive_count}")
# print(f"Negative: {negative_count}")
# print(f"Zero: {zero_count}")

# products = ['laptops', 'Mice', 'Keyboards', 'Monitors', 'Cables']
# quantities = [3, 12, 2, 8, 4]
# # Loop through the index numbers: 0, 1, 2, 3, 4
# for i in range(len(products)):
#   if quantities[i] < 5:
#     print(f"Restock needed: {products[i]}")
#   else:
#     print(f"{products[i]} stock is okay")

