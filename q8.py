# Section 4 — File Handling and JSON (10 Marks) 
# Q8. File Handling — Employee System: (5 Marks)
# • Create 'employees.txt' and write 5 employees with salary 
# • Read and print the file • Append 2 more employees
# • Read and print updated file 
# • Check if file exists using os.path.exists() 
# • Delete the file

import os 
with open("employees.txt", "w") as  file:

    file.write("Rahul - 30000\n")
    file.write("Priya - 35000\n")
    file.write("Aman - 28000\n")
    file.write("Sneha - 40000\n")
    file.write("Rohan - 32000\n")
print(file.read())
file.close()
with open("employees.txt", "a") as file:
    file.write("Anjali - 37000\n")
    file.write("Vikas - 29000\n")

print("Updated Employee Records:")
with open("employees.txt", "r") as file:
    print(file.read())

if os.path.exists("employees.txt"):
    print("File exists.")
else:
    print("File does not exist.")

    os.remove("employees.txt")
    print("File deleted.")
 