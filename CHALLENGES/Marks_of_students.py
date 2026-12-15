marks = {
    'Eric': 80, 
    'Aline': 45,
    'Paul': 70,
}

# Print Aline's mark
print(f"Aline's mark is {marks['Aline']}")

# Loop and print each student with their mark, like Eric: 80
for name, mark in marks.items():
  print(f"{name}: {mark}")
  
# Print who passed (50 or more)
for name, mark in marks.items():
  if mark >= 50:
    print(f"{name}: Pass")
  else:
    print(f"{name}: Fail")
    
# Print the average mark
total = sum(marks.values())
average = total / len(marks)
print(f"The average marks: {average}")