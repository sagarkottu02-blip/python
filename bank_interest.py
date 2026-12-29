p=float(input("enter principal amount: "))
r=float(input("enter interset rate: "))
t=float(input("enter time in years: "))
si=(p*r*t)/100
ci=p*(1+r/100)**t-p
print("simple interest:",si)
print("compound interest:",ci)
