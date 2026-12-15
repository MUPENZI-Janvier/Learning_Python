a = {
  'x': 1,
}

b = a # Not a copy
b['x'] = 99
print(a)

# The right way to copy
b = a.copy() # b is a copy of a now.
b['x'] = 2020
print(a)
print(b)