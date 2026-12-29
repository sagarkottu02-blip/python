salary=float(input("Enter basic salary: "))
hra=salary*0.20
da=salary=0.10
gross=salary+hra+da
deduction=salary*0.05
net=gross-deduction
print("gross salary:",gross)
print("deducations:",deduction)
print("net salary:",net)