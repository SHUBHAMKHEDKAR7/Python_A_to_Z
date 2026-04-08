"""
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate a for loop operations
Author: Shubham Khedkar
Date: 2026-04-08
"""
# for loop is used to iterate over a sequence (like a list, tuple, string) or other iterable objects
friends = ["Rolf" , "Bob" , "Jen" , "Anne"]
for friend in friends :
    print(friend)   

students = [
    {"name" : "Rolf" , "Grade" : 75},
    {"name" : "Bob" , "Grade" : 85},
    {"name" : "Jen" , "Grade" : 95},
    {"name" : "Anne" , "Grade" : 65}     
]
for student in students :
    name = student["name"]
    grade = student["Grade"]
    print(f"{name} : {grade}")