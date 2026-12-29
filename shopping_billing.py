n = int(input("Enter number of products: "))
total = 0

for i in range(n):
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    total += price * quantity

print("Subtotal:", total)

discount = total * 0.10
final_bill = total - discount

print("Discount:", discount)
print("Final Bill:", final_bill)