import random
secret = random.randint(1,20)

while True:
    guess = int (input("Enter the number(1-20): "))

    if guess == secret:
        print ("Wow you have got it right")
        break

    elif guess > secret:
        print ("oh too high")

    else :
        print ("oh too low")
        