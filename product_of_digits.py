num=int(input("enter number: "))
product=1
if num==0:
    product=0
while num>0:
    digit=num%10
    product*=digit
    num//=10
    print("product of digits =",product)