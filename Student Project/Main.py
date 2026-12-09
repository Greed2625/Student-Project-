# from Student import avg, max, min, check_status

# name = input("Enter student name: ")
# grades = [20, 15]

# average = avg(grades)
# highest = max(grades)
# status = check_status(average)

# print()
# print("student:", name)
# print("Avg =", average)
# print("max =", highest)
# print("status =", status)

# ---------------------------------------------

# second try 

from Student import avg, max, min, check_status

name = input("Enter student name: ")
count = int(input("How many grades? "))

grades = []
for i in range(count):
    g = float(input("Enter grade: "))
    grades.append(g)

average = avg(grades)
highest = max(grades)
status = check_status(average)

print()
print("student:", name)
print("Avg =", average)
print("max =", highest)
print("status =", status)