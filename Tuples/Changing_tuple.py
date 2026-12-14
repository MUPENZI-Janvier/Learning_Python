# A tuple
birthday = (14, 'December', 2000)

temp_list = list(birthday) # tuple to list
temp_list[0] = 20 # Change it

birthday = tuple(temp_list) # list to tuple
print(birthday)