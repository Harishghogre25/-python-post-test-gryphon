import os

# Create and write 5 employees with salary
with open("employees.txt", "w") as file:
    file.write("Amit - 30000\n")
    file.write("Priya - 35000\n")
    file.write("Rahul - 28000\n")
    file.write("Sneha - 40000\n")
    file.write("Vikas - 32000\n")

# Read and print the file
print("Employees in file:")
with open("employees.txt", "r") as file:
    print(file.read())

# Append 2 more employees
with open("employees.txt", "a") as file:
    file.write("Neha - 37000\n")
    file.write("Rohit - 45000\n")

# Read and print updated file
print("Updated Employee List:")
with open("employees.txt", "r") as file:
    print(file.read())

# Check if file exists
if os.path.exists("employees.txt"):
    print("File exists.")
else:
    print("File does not exist.")

# Delete the file
os.remove("employees.txt")
print("File deleted successfully.")

# Verify deletion
if not os.path.exists("employees.txt"):
    print("File no longer exists.")