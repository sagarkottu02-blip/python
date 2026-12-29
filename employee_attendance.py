total_days = int(input("Enter total working days: "))
present = int(input("Enter present days: "))

absent = total_days - present
percentage = (present / total_days) * 100

print("Present Days:", present)
print("Absent Days:", absent)
print("Attendance Percentage:", percentage)

if percentage >= 75:
    print("Attendance: Eligible")
else:
    print("Attendance: Not Eligible")