price=int(input("enter the price : "))
discount=float(input("enter the discount : "))
discount_price=price*discount/100
final_price=price-discount_price
print("discount_price : ",discount_price)
print("Final price : ",final_price)