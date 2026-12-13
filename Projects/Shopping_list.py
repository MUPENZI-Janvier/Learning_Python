# Shopping list
items = ['bread', 'milk', 'eggs']

# Add 'sugar'
items.append('sugar')

# Check if 'milk' is in the list and print True or False.
print('milk' in items)

# Remove 'bread'
items.remove('bread')

# Use a for loop to print each remaining item on its own line
for i, item in enumerate(items, start= 1):
  print(f"{i}. {item.title()}")