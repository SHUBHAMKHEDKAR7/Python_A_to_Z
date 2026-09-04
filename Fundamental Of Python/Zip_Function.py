"""
file :- Zip_Function.py
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate a zip function
Author: Shubham Khedkar
Date: 2026-04-08
"""
#first we see how program works without zip function

friends = ['Shubham' , 'Rohit' , 'Abhi' , 'Sahil']
time_since_seen = [2 , 3 , 4 , 5]
dict = ([("Shubham" , 2) , ("Rohit" , 3) , ("Abhi" , 4) , ("Sahil" , 5)])
long_timers = {friends[i] : time_since_seen[i] 
               for i in range(len(friends))}
print(long_timers)

#But if you want to reduce the length of program for that you use zip function 

x = dict(zip(friends , time_since_seen))
print(x)