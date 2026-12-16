expenses = []
while True:
    print()
    print("1. Add expense")
    print("2. List expense")
    print("3. Show total")
    print("4. Quit")

    choice = input ("Choose an option: ")

    if choice == "1":
        category = input("Category: ")
        amount = float(input("Amount: "))
        expense = {"category": category, "amount": amount}
        expenses.append(expense)
        print("Expense added!")
    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses yet.")
        else:
            for e in expenses:
                print(e["category"], e["amount"])
    elif choice == "3":
         total = 0
         for e in expenses:
            total = total + e["amount"]
         print("Total spent:", total)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")