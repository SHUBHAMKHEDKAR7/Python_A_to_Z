"""
Program Title: Basic Python Program
Aim: To demonstrate a Advanced Sets operations
Author: Shubham Khedkar
Date: 2026-03-04
"""
#DIFFERENCE SET OPERATION 
art_friend = {"Rolf" , "Anne" , "Jen"}
Science_Friend = {"Jen" , "Charlie"}

art_but_not_science = art_friend.difference(Science_Friend)
print(art_but_not_science)

science_but_not_art = Science_Friend.difference(art_friend)
print(science_but_not_art)