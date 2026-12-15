contacts = {
    'Eric': '0781111111', 
    'Aline': '0782222222',
    'Paul': '0783333333',
}

#1. Print 'Paul's number
print(f"Paul's number is: {contacts['Paul']}")

#2. Add 'Sandra': '0784444444'
contacts['Sandra'] = '0784444444'

#3. Aline changed her number to '0785555555'
contacts['Aline'] = '0785555555'

#4. Remove Eric
contacts.pop('Eric')

#5. Print whether 'Eric is still in the contacts
if 'Eric' in contacts:
    print("Yes, 'Eric' is in the contact list.")
else:
    print("No, 'Eric' is not in the contact list.")
  
#6. Print every contact as namber -> number
for name, contact in contacts.items():
    print(f"{name.title()} -> {contact}")
    
#7. Print hwo many contacts you have
print(f"We have {len(contacts)} contacts so far.")