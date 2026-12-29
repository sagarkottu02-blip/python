menu = {
    1: ("Idly", 40),
    2: ("Dosa", 50),
    3: ("Meals", 100),
    4: ("Biryani", 150)
}

total = 0

while True:
    print("\nFood Menu")
    for key, value in menu.items():
        print(key, value[0], "- Rs.", value[1])

    print("5. Finish Order")

    choice = int(input("Select item: "))

    if choice == 5:
        break

    if choice in menu:
        quantity = int(input("Enter quantity: "))
        if quantity > 0:
            total += menu[choice][1] * quantity
        else:
            print("Invalid quantity")
    else:
        print("Invalid item")

print("Final Bill: Rs.", total)