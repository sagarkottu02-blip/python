amount=float(input("enter order amount: "))
if amount>=2000:
    discount=amount * 0.20
elif amount>=1000:
    discount=amount * 0.10
else:
    discount=0

total = amount-discount

print("order amount =",amount)
print("discount =",discount)
print("final bill =",total)