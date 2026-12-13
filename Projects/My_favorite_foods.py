# A List of my favorite foods
foods = ['rice', 'beans','chips', 'fish']

# Print the whloe list
print(foods)

# Print the first food
print(f"The first food on the list is: {foods[0].title()}")

# Print the last food
print(f"The last food on the list is: {foods[-1].title()}")

# Add 'banana' at the end of the list
foods.append("banana")
print(foods)

# Remove 'chips'
foods.remove('chips')
print(foods)

# Print how many foods you have
print(f"I have {len(foods)} foods in the list.")