name = input("Enter student name: ")

marks = []

for i in range(1, 6):
    mark = int(input(f"Enter subject {i} marks: "))
    marks.append(mark)

total = sum(marks)
percentage = total / 5

if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 35:
    grade = "D"
else:
    grade = "Fail"

print("\n--- Student Report ---")
print("Name:", name)
print("Total:", total)
print("Percentage:", percentage)
print("Grade:", grade)
