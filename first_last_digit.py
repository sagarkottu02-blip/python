num=int(input("enter a number: "))
last=num%10
while num>=10:
    num//= 10
first=num
print("first digit =",first)
print("last digit =",last)