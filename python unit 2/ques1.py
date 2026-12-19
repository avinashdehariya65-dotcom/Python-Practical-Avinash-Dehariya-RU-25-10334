#Student Marks Using Dictionary
students = {
    "Aman": 80,
    "Ravi": 75,
    "Rahul": 90,
    "Sumit": 85
}

total = sum(students.values())
average = total / len(students)

print("Student Details:")

for name, marks in students.items():
    print(name, marks)

print("Average:", average)
print("Highest Marks:", max(students.values()))