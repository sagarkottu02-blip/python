usage = []

for i in range(1, 8):
    units = float(input(f"Enter day {i} usage: "))
    usage.append(units)

total = sum(usage)
average = total / 7
maximum = max(usage)

print("Total Usage:", total)
print("Average Usage:", average)
print("Maximum Usage:", maximum)
