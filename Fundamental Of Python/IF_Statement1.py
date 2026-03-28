"""
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate a if statement operations
Author: Shubham Khedkar
Date: 2026-03-13
"""

friend = ["Rolf" , "Bob" , "Jen" , "Anne"]
Time_since_seen = [3 , 7 , 15 , 11]
long_time = {
    friend[i] : Time_since_seen[i]
    for i in range (len(friend))
    if Time_since_seen[i] > 5
}

a = 5
b = 10
print(a)
print(b)
a = (a + b) - (b = a)
print(a)
print(b)