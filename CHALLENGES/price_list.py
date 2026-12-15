prices = {
    'milk': 1200,
    'bread': 800,
    'eggs': 3000,
}

#1. Add 'sugar': 1500
prices['sugar'] = 1500

#2. Remove 'bread'
prices.pop('bread')

#3. Check if 'milk' is in the dictionary
print('milk' in prices)

#4. Print the total of all prices
total = sum(prices.values())
print(f"The total price is: {total}")
