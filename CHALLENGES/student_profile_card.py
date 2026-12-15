student = {
  'name': 'Mupenzi', 
  'age': 20,
  'course': 'Networking',
  'year': 1,
  'program': 'Day'
}

#1. print the course
print(f"You're taking {student['course']}")

#2. Change the year to 2
student['year'] = 2

#3. Add a new key 'city' with the value 'Kigali'
student['city'] = 'Kigali'

#4. Delete the key 'age'
del student['age']

#5. Print the neatly, one key: value per line
for key, value in student.items():
  print(f"{key}: {value}")
  
  