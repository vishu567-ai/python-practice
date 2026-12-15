n = int (input(" Enter the number: "))

result = 1 

for i in range (1,n+1):
    result = result * i

print(f"factorial of {n} is {result}")
