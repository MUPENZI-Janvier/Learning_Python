shop = {
    'milk': {'price': 1200, 'stock': 10},
    'bread': {'price': 800, 'stock': 0},
    'eggs': {'price': 3000, 'stock': 5},
}

#1. Print the price of eggs
print(f"The price of eggs is: {shop['eggs']['price']} Rwf")

#2. You sold 3 milk. Reduce milk's stock by 3 and print the new stock
shop['milk']['stock'] -= 3
print(f"Milk remaining: {shop['milk']['stock']}")

#3. Restock bread: set its stock to 20
shop['bread']['stock'] = 20
print(shop)

#4. Loop through the shop and print each product in the stock and price
for name, info in shop.items():
    print(f"{name}: {info['stock']} in stock at {info['price']} RWF.")
    
#5. The total stock value

total = 0

for info in shop.values():
  total += info['price'] * info['stock']
  
print(f"The total value: {total} RWF")