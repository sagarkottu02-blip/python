num=int(input("enter number:"))
temp=num
digits=len(str(num))
total=0
while temp>0:
    digit=temp%10
    total+=digit**digits
    temp//=10
if num>=0 and total==num:
    print("Armstrong number")
else:
    print("not an armstrong number")