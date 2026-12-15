# Accessing values
student = {
  'name': 'Eric', 
  'age': 20, 
  'course': 'Networking',
}

print(student['name'])
print(student['age'])
print(student['course'])
print(student.get('phone'))
print(student.get('phone', 'N/A'))