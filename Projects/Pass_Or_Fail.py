# Marks of the students
marks = [45, 80, 30, 65]
passed = 0

for mark in marks:
  if mark >= 50:
    print(mark, "Pass")
    passed += 1
  else:
    print(mark, "Fail")


print(f"{passed} passed while {len(marks) - passed} failed")