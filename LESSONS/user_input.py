# Getting the information from the user
name = input("What is your name: ")
print(name)

# Let's greet the user
greeting = f"Hello {name.title()}, how can I help you today?"
print(greeting)


# Ask the user to enter a number
number = int(input("Enter a number and I will tell you if it's odd or even: "))

# Writing an if-else statement to make decision
if number % 2 == 0:
  print("The number is even.")
else:
  print("The number is odd.")
