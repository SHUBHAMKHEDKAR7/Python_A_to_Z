"""
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate a slicing operation
Author: Shubham Khedkar
Date: 2026-04-08
"""
# slicing is used to extract a portion of a sequence (like a string, list, or tuple) by specifying a range of indices
friends = ["Rolf" , "Bob" , "Jen" , "Anne" , "Charlie"]

#Print all element except the first
print(friends[1:])

#print 3rd and 4th element 
print((friends[2:4]))

#Skip the 4th element 
print(friends[:4] + friends[5:])

#print all element 
print(friends[:])

#print the last 3 element
print(friends[-3:])

#print the first 3 element
print(friends[:-2])

#reverse the list
print(friends[::-1])