"""
file :- Eunumerate_function.py
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate an enumerate function
Author: Shubham Khedkar
Date: 2026-09-04
"""
#enumerate function adds a counter to an iterable and returns it in a form of enumerate object
friends = ['Shubham' , 'Rohit' , 'Abhi' , 'Sahil']

for counter , friend in enumerate(friends):
    print(counter , friend)
print(list(enumerate(friends)))
print(dict(enumerate(friends)))