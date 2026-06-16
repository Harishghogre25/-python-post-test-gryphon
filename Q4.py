#Custom Exception 1
class InvalidAgeError(Exception):
    pass

# Custom Exception 2
class InvalidMarksError(Exception):
    pass


try:
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    marks = float(input("Enter Marks: "))

    if age < 15 or age > 30:
        raise InvalidAgeError("Age must be between 15 and 30")

    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100")

    print("Student registered successfully!")

except InvalidAgeError as e:
    print("InvalidAgeError:", e)

except InvalidMarksError as e:
    print("InvalidMarksError:", e)

finally:
    print("Registration process completed.")

