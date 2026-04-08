"""
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate a while loop operations
Author: Shubham Khedkar
Date: 2026-04-08
"""
# while loop is used to execute a block of code repeatedly until a certain condition is met
user_input = input("Do you want to continue ? (yes/no) : ")
i = 0
while user_input == "yes" and i < 5:
    print("We Are runnig")
    i += 1

print("We Stopped")
