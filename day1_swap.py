a = int (input("Enter a: "))
b = int (input("Enter b: "))

print(f"Before: a = {a}, b = {b}")

temp = a 
a = b
b = temp

print(f"after: a = {a}, b = {b}")
