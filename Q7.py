students = {"Amit", "Rahul", "Priya", "Sneha", "Amit", "Rahul"}


print("Students Set:", students)


students.add("Neha")
students.add("Rohan")

print("Updated Set:", students)

marks_dict = {
    "Amit": 82,
    "Rahul": 68,
    "Priya": 55,
    "Sneha": 76
}


for student, marks in marks_dict.items():
    if marks >= 75:
        print(student, "-", marks, ": Distinction")
    elif marks >= 60:
        print(student, "-", marks, ": Pass")
    else:
        print(student, "-", marks, ": Fail")