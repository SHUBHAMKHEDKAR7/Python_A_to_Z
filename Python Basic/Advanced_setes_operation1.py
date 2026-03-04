"""
Program Title: Basic Python Program
Aim: To demonstrate a Advanced Sets operations
Author: Shubham Khedkar
Date: 2026-03-04
"""
#SYMMMETRIC  DIFFERENCE OPERATION 
art_friends = {"Rolf" , "Anne" , "Jen"}
science_friends = {"Jen" , "Charlie"}

Not_in_both = art_friends.symmetric_difference(science_friends)
print(Not_in_both)
