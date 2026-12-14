# Slicing
days = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')

#1. 'Monday' through 'Friday'
print(days[:5])

#2. Grab the weekend
print(days[-2:])

#3. Every other day
print(days[::2])

#4. Midweek slice
print(days[1:4:1])

#5. Reverse the week
print(days[::-1])