# Section 2 — Exception Handling (10 Marks) 
# Q4. Create a Student Registration System: (5 Marks)
# • Create your own exception: InvalidAgeError
# • Create your own exception: InvalidMarksError
# • Ask user to enter: name, age, marks 
# • If age < 15 or age > 30 → raise InvalidAgeError 
# • If marks < 0 or marks > 100 → raise InvalidMarksError 
# • If valid → print 'Student registered successfully!'


Student = {}

class InvalidAgeError(Exception):
    pass
class InvalidMarksError(Exception):
    pass

name = input("Enter your name: ")
age = int(input("Enter your age: "))
marks = int(input("Enter your marks: "))

if age < 15 or age > 30:
    raise InvalidAgeError("Invalid age")
if marks < 0 or marks > 100:
    raise InvalidMarksError("Invalid marks")

Student["name"] = name
Student["age"] = age
Student["marks"] = marks

print("Student registered successfully!")
print(Student)