balance=5000
while True:
    print("\n 1. check Balance")
    print("2. Deposite")
    print("3. withdraw")
    print("4, Exit")
    choice=int(input("Enter choice: "))
    if choice ==1:
        print("Balance",balance)
    elif choice ==2:
        amount=float(input("enter deposit amount: "))
        if amount>0:
            balance+=amount
            print("deposite successful")
        else:
            print("Invalid amount")
    elif choice==3:
        amount=float(input("Enter withdrawal amount:"))
        if 0<amount<=balance:
            balance-=amount
            print("withdrawal successful")
        else:
            print("Insufficient balance or invalid amount")
    elif choice==4:
        print("Thank You")
    else:
        print("Invalid choice")