# Unpacking (a tuple's superpower)
birthday = (14, 'December', 2000)

day, month, year = birthday

print(day)
print(month)
print(year)
print(birthday[1])

server = ("192.168.1.1", 80)
ip, port = server

print(f"Connecting to {ip} on port {port}")

a = 10
b = 20
print(a, b)

a, b = b, a
print(a, b)