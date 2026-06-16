# Q7. Set & Dictionary Operations: (6 Marks) 
# • Create a set of 6 students (with 2 duplicates)
# • Print set — duplicates automatically removed 
# • Add 2 new students to set 
# • Create a dictionary of 4 students with their marks
# • Loop through dictionary: → marks >= 75: print 'Distinction'
#                          → marks >= 60: print 'Pass' 
#                           → marks < 60 : print 'Fail'



Student = {"Rohan","Deepak","Chirag","Ravi","Deepak","Ravi"}
print(Student)
Student.add("Rahul")
Student.add("Gaurav")
print(Student)

Marks = {
    "Rohan":86,
    "Deepak":74,
    "Ravi":55,
    "Chirag":90
}
for name, marks in Marks.items():
    if marks >= 75:
        print(name, "Distinction")
    elif marks >= 60:
        print(name, "Pass")
    else:
        print(name, "Fail")


