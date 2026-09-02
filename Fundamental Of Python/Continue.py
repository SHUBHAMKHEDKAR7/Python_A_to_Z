"""
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate a continue statement in loops
Author: Shubham Khedkar
Date: 2026-04-08
"""
# continue statement is used to skip the rest of the code inside a loop for the current iteration only
cars = ["ok" , "ok" , "ok" , "faulty" , "ok" , "ok"]

for status in cars :
    if status == "faulty" : 
        print("this car is faulty")
        continue
    print(f"This car is {status}.")