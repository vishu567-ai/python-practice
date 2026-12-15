n = int (input("Enter a number : "))

new = 0

while n > 0:
    digit = n % 10
    new = new * 10 + digit
    n = n // 10

print (f"Reversed : {new}")

    