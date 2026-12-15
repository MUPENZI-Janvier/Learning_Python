# Adding and changing items
student = {
  'name': 'Eric',
  'age': 20,
}

student['phone'] = '0781111111'
print(student)

student['age'] = 21
print(student)

student.update({
  'course': 'Netowrking', 
  'year': 1,
  'grade': 'A',
})

print(student)

