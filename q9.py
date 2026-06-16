# Q9. JSON — Student Database: (5 Marks)
# • Create a list of 4 students: Each student: name, age, city, course, marks
# • Save to 'students.json' with indent=4 
# • Read the file back
# • Print only students with marks > 70 
# • Print total number of students

import json 
Students = [
    {
        "name": "Rahul",
        "age": 20,
        "city": "Bhopal",
        "course": "B.Tech",
        "marks": 85
    },
    {
        "name": "Priya",
        "age": 25,
        "city": "Mumbai",
        "course": "M.Tech",
        "marks": 72
    },
    {
        "name": "Aman",
        "age": 22,
        "city": "Delhi",
        "course": "B.Sc",
        "marks": 68
    },
    {
          "name": "Sneha",
        "age": 21,
        "city": "Pune",
        "course": "B.Tech",
        "marks": 90
    } 
]


with open("students.json", "w") as file:
    json.dump(Students, file, indent=4)

with open("students.json", "r") as file:
    Students = json.load(file)
    
for student in Students:
    if student["marks"] > 70:
        print(student)

print("Total number of students:", len(Students))
