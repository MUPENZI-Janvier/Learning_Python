# Asking the user for a number
number = int(input("Enter a number: "))

# Check whether a number is a multiple of 10
if number % 10 == 0:
  print("Congrats, the number is a multiple of 10!")
else:
  print("Ooops! The number is NOT a multiple of 10. Try again")