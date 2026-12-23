a=int(input("enter first number" ))
b=int(input("enter second nummber:"))
x=a
y=b
while y!=0:
    x,y=y,x%y
if  a==0 or b==0:
    lcm=0
else:
    lcm=a*b//x
print("lcm =",lcm)