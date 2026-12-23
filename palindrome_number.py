num=int(input("enter the number :"))
temp=num
reverse=0
while temp>0:
    digit=temp%10
    reverse=reverse*10+digit
    temp//=10
if num>=0 and num==reverse:
    print("palindrome number")
else:
    print("not palindrome number")