balance = 0

while True:
    print("\n1. Add Money")
    print("2. Spend Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        amount = float(input("Enter amount: "))
        if amount > 0:
            balance += amount
            print("Money Added Successfully")
        else:
            print("Invalid amount")

    elif choice == 2:
        amount = float(input("Enter spending amount: "))
        if 0 < amount <= balance:
            balance -= amount
            print("Payment Successful")
        else:
            print("Insufficient Balance or Invalid Amount")

    elif choice == 3:
        print("Wallet Balance:", balance)

    elif choice == 4:
        print("Thank You")
        break

    else:
        print("Invalid Choice")