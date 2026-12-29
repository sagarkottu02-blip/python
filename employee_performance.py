name = input("Enter employee name: ")

attendance = float(input("Enter attendance percentage: "))
tasks = float(input("Enter task completion percentage: "))
score = float(input("Enter performance score: "))

average = (attendance + tasks + score) / 3

print("\nEmployee Performance Report")
print("Employee Name:", name)
print("Attendance:", attendance, "%")
print("Task Completion:", tasks, "%")
print("Performance Score:", score)
print("Overall Performance:", average)

if average >= 90:
    print("Rating: Excellent")
elif average >= 75:
    print("Rating: Very Good")
elif average >= 60:
    print("Rating: Good")
elif average >= 40:
    print("Rating: Average")
else:
    print("Rating: Needs Improvement")