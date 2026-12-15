student = {
  'name': 'Eric', 
  'age': 20,
}

print('name' in student)
print('phone' in student)
print('Eric' in student)

if 'phone' in student:
  print(student['phone'])
else:
  print("No phone number saved.")