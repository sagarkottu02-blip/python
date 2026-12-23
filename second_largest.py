a=int(input("enter first number: "))
b=int(input("enter second number:"))
c=int(input("enter third number:"))

if a>=b and a>=c:
    second=max(b,c)
elif b>=a and b>=c:
    second=max(a,c)
else:
    second=max(a,b)
print("second largest =",second)