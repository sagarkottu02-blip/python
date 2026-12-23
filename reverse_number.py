num=int(input("enter a number: "))
reverse=0
temp=num
while temp>0:
    digit =temp%10
    reverse=reverse*10+digit
    temp//=10
if num<0:
    reverse=-reverse
print("Reversed number =",reverse)