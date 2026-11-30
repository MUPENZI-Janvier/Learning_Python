# A dictionary storing alien features
# alien_1 = {
#   'color': 'green',
#   'points': 5,
# }

# alien_1['x_position'] = 0
# alien_1['y_position'] = 25

# print(alien_1)

# alien_1['height'] = '173 cm'
# print(alien_1)

# print(f"The alien's color is: {alien_1['color']}")
# print(f"The alien's points are: {alien_1['points']}")

# new_points = alien_1['points']
# # print(f"You just earned {new_points} points")
# print("You just earned " + str(new_points) + " points!")


# Starting with an empty dictiory
# alien_1 = {}

# alien_1['name'] = 'Apoxia'
# alien_1['color'] = 'blue'
# alien_1['points'] = 8
# alien_1['x_position'] = 0
# alien_1['y_position'] = 45

# print(alien_1)

# print(f"The alien's color is {alien_1['color']}")

# alien_1['color'] = 'yellow'

# print(f"The aline's color is {alien_1['color']} now.")

# alien_1 = {
#   'x_position': 0,
#   'y_position': 25,
#   'speed': 'medium',
# }


# del alien_1['speed']

# print(alien_1)
# print(f"Original x_position: {alien_1['x_position']}")

# Move the alien to the right
# Determine how far to move the alien based on its current speed.
# if alien_1['speed'] == 'slow':
#   x_increment = 1
# elif alien_1['speed'] == 'medium':
#   x_increment = 2
# else:
#   # This must be a fast alien
#   x_increment = 3
  
# # The new position is the odl position plus the increment
# alien_1['x_position'] = alien_1['x_position'] + x_increment

# print(f"New x-position: {alien_1['x_position']}")

# if alien_1['y_position'] == 20:
#   y_increment = 10
# elif alien_1['y_position'] == 29:
#   y_increment = 11
# else:
#   y_increment = 100
  
  
# alien_1['y_position'] = alien_1['y_position'] + y_increment

# print(f"New Y-position is: {alien_1['y_position']}")

# favorite_language = {
#   'jen': 'python',
#   'sarah': 'C',
#   'edward': 'ruby', 
#   'phil': 'python',
# }

# print("The following languages have been mentioned:")
# for index, language in enumerate(sorted(set(favorite_language.values())), start=1):
#   print(f"{index}. {language.title()}")

# for name in sorted(favorite_language.keys()):
#   print(f"{name.title()}, thank you for taking the poll!")

# friends = ['phil', 'sarah']
# for name in favorite_language.keys():
#   print(name.title())
  
#   if name in friends:
#     print(f"Hi {name.title()}, I see your favorite language is {favorite_language[name].title()}!")

# for name, language in favorite_language.items():
#   print(f"{name.title()}'s favorite language is {language.title()}.")

# for name in favorite_language.keys():
#   print(name.title())
  
# for language in favorite_language.values():
#   print(language.upper())

# print(f"Sarah's favorite programming language is {favorite_language['jen'].upper()}")

# user_0 = {
#   'username' : 'efermi',
#   'first' : 'enrico',
#   'last' : 'fermi',
# }

# for key, Value in user_0.items():
#   print(f"\nKey: {key}")
#   print(f"\nValue: {Value}")

# alien_0 = {
#   'color': 'green',
#   'points': 5,
# }

# alien_1 = {
#   'color': 'yellow',
#   'point': 10,
# }

# alien_2 = {
#   'color': 'red',
#   'points': 15,
# }

# aliens = [alien_0, alien_1, alien_2]

# for alien in aliens:
#   print(alien)

# # Make an empty list for storing aliens
# aliens = []

# # Make 30 green aliens
# for alien_number in range(30):
#   new_alien = {'color': 'green', 'points': 5, 'speed': 'slow'}
#   aliens.append(new_alien)
  

# for alien in aliens[0:3]:
#   if alien['color'] == 'green':
#     alien['color'] = 'yellow'
#     alien['speed'] = 'medium'
#     alien['points'] = 10
    
# # Show the first 5 aliens
# for alien in aliens[0:]:
#   print(alien)
  
# print("...")
    
    
# # Store information about a pizza being ordered
# pizza = {
#   'crust': 'thick',
#   'toppings': ['mushroom', 'extra cheese'],
# }

# # Summarize the order.
# print("You ordered a " + pizza['crust'] + "-crust pizza" + " with the following toppings:")

# for topping in pizza['toppings']:
#   print("\t" + topping)

# favorite_languages = {
#   'jen': ['python', 'rub'],
#   'sarah': ['C'],
#   'edward': ['ruby', 'go'],
#   'phil': ['python', 'haskell'],
# }

# for name, languages in favorite_languages.items():
#   print("\n" + name.title() + "'s favorite languages are:")
#   for language in languages:
#     print("\t" + language.title())

# users = {
#   'aeinstein': {
#     'first': 'albert',
#     'last': 'einstein',
#     'location': 'princeton',
#   },
  
#   'mcurie': {
#     'first': 'marie', 
#     'last': 'curie', 
#     'location': 'paris',
#   },
# }

# for username, user_info in users.items():
#   print("\nUsername: " + username)
#   full_name = user_info['first'] + " " + user_info['last']
#   location = user_info['location']
  
#   print("\tFull name: " + full_name.title())
#   print("\tLocation: " + location.title())


# student = {
#   'name': 'Sonia',
#   'course': 'IT',
# }

# for key, value in student.items():
#   print(f"{key}: {value}")



