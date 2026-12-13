# List of the names
names = ['Paul', 'Aline', 'Eric', 'Sandra']

# Print the names as a numbered list starting from 1
for i, name in enumerate(names, start=1):
    print(f"{i}. {name.title()}")
  
# Sort the names alphabetically
names.sort(key=str.lower)
print(names)

# Print how many names there are
print(f"We have {len(names)} names in the list.")
  
