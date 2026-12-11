# # 1. Define the function
# def greet():
#   print("Hello! Welcome to Pyhton.")
  
# # 2. Call the function to run it
# greet()

# # Passing data to the function
# def greet_user(name):
#   print(f"Hello, {name.title()}")
  
# greet_user("mupenzi")
# greet_user("alice")

# def introduce(name, role="Student"):
#   print(f"{name.title()} is a {role}.")
  
# introduce("Sonia")
# introduce("David", 'Developer')

# def add_numbers(a, b):
#   total = a + b
#   return total

# result = add_numbers(5, 6)
# print(result)

def calculate_tax(price):
  tax = price * 0.18
  return price + tax

final_price = calculate_tax(1000)
print(final_price)


