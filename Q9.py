import json
students = [
    {"name": "Amit", "age": 20, "city": "Delhi", "course": "BCA", "marks": 85},
    {"name": "Priya", "age": 21, "city": "Mumbai", "course": "BSc", "marks": 72},
    {"name": "Rahul", "age": 22, "city": "Bhopal", "course": "BCom", "marks": 65},
    {"name": "Sneha", "age": 20, "city": "Pune", "course": "BTech", "marks": 78}
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)


with open("students.json", "r") as file:
    data = json.load(file)


print("Students with marks > 70:")
for student in data:
    if student["marks"] > 70:
        print(student)

# Print total number of students
print("\nTotal number of students:", len(data))