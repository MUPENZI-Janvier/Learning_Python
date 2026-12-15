student = {
  'name': 'Mupenzi', 
  'age': 25, 
  'city': 'Kigali',
  'country': 'Rwanda',
  'course': 'Newtworking', 
  'grade': 'A',
}

print(len(student))

for key in student.keys():
    print(key)
    
for value in student.values():
  print(value)
  
# Looping through both (the most useful)
for key, value in student.items():
    print(f"{key} = {value}")
    
print()

print(student.keys())
print(student.values())
print(student.items())