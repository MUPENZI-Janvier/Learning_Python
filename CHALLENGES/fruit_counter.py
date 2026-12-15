fruits = ['apple', 'banana', 'mango', 'banana', 'apple']
count = {}

# Count each fruit
for fruit in fruits:
    if fruit in count:
       count[fruit] += 1
    else:
       count[fruit] = 1

print(count)


for fruit, number in count.items():
    print(f"{fruit}: {number}")