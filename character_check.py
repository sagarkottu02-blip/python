ch=input("enter a character :")
if len(ch)!=1:
    print("enter only one character :")
elif ch.isupper:
    print("uppercase :")
elif ch.islower:
    print("lowercase :")
elif ch.isdigit:
    print("digit:")
else:
    print("sepcial character ")