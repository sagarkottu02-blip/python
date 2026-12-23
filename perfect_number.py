num=int(input("enter number:"))
total=0
for i in range(1,num):
    if num%i==0:
        total+=i 
if num>0 and total ==num:
        print("perfect number")
else:
        print("not a perfact number")
