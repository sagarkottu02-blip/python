balance=10000
amount =int(input("enter withdrawal amount: "))
if amount<=0:
    print("Invaild amount")
elif amount <=0:
    print("enter amount in multiples of 100")
elif amount <=balance:
    balance=balance-amount
    print("withdrawal sucessful")
    print("Remaining balance =",balance)
else:
    print("Insufficient balance")