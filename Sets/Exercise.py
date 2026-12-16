# #1. A set of five foods
# foods = {'noodles', 'ibitoki', 'rice', 'chips'}

# # Add one food
# foods.add('meat')

# # Remove one
# foods.remove('noodles')
# print(foods)

# #2. Remove duplicates using a set
# numbers = [3, 5, 3, 7, 5, 9]

# set_number = set(numbers) # List to set to remove duplicates

# unique_numbers = list(set_number) # Set to list
# print(unique_numbers)

# #3. Manipulating two sets
# team_a = {'Eric', 'Anna', 'Paul'}
# team_b = {'Paul', 'Rita', 'Anna', 'John'}

# # Find people in both teams
# print(f"People in both teams: {team_a & team_b}")

# # All people combined
# print(f"All peopel in both teams: {team_b | team_a}")

# # People only in team A
# print(f"People only in team A: {team_a - team_b}")

registered_students = {'Mupenzi', 'Janvier', 'Byiringiro', 'Sonia'}

name = input("Enter your name: ").title().strip()

if name in registered_students:
    print(f"{name} is registered.")
else:
    registered_students.add(name)
    print(f"{name} has been registered successfully.")
    
print(registered_students)
  
        
      
          
    