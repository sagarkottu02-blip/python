print("Available Movies")
print("1. Action Movie")
print("2. Comedy Movie")
print("3. Drama Movie")

movie = int(input("Select movie: "))
quantity = int(input("Enter ticket quantity: "))

print("1. Silver - Rs. 150")
print("2. Gold - Rs. 250")
print("3. Premium - Rs. 350")

seat = int(input("Select seat category: "))

if seat == 1:
    price = 150
elif seat == 2:
    price = 250
elif seat == 3:
    price = 350
else:
    price = 0

if movie in [1, 2, 3] and price > 0 and quantity > 0:
    total = price * quantity
    print("Booking Successful")
    print("Total Amount: Rs.", total)
else:
    print("Invalid Selection")