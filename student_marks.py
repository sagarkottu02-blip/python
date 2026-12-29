marks = []

for i in range(1, 6):
    m = int(input(f"Enter subject {i} marks: "))
    marks.append(m)

total = sum(marks)
average = total / 5

print("Total:", total)
print("Average:", average)

if min(marks) < 35:
    print("Result: Fail")
elif average >= 90:
    print("Grade: A")
    print("Result: Pass")
elif average >= 75:
    print("Grade: B")
    print("Result: Pass")
elif average >= 50:
    print("Grade: C")
    print("Result: Pass")
else:
    print("Grade: D")
    print("Result: Pass")