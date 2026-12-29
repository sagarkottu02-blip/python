print("Mobile Recharge plans")
print("1. Rs.199")
print("2. Rs.299")
print("3. Rs.599")
choice=int(input("seclet a plan:"))
if choice ==1:
    amount=199
elif choice ==2:
    amount=299
elif choice ==3:
    amount=399
elif choice ==4:
    amount=599
else:
    amount=0
if amount>0:
    print("Recharge Successful")
    print("Recharge Amount: Rs.",amount)
else:
    print("Invalid plan")