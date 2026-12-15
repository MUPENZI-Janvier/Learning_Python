marks = {
    'Eric': 80, 
    'Aline': 45, 
    'Paul': 70,
    'Sandra': 92,
  }

grades = {}

for name, mark in marks.items():
    if mark >= 80:
       grades[name] = "A"
    elif 60 <= mark <= 79:
        grades[name] = "B"
    elif 59 <= mark <= 50:
        grades[name] = "F"
    else:
      grades[name] = "F"
      
for name, grade in grades.items():
    print(f"{name}: {grade}")


count = 0
for letter in grades.values():
    if letter == 'A':
       count += 1
      
print(f"Number of 'A' grades: {count}")
    
    