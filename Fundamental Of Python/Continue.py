"""
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate a break statement in loops
Author: Shubham Khedkar
Date: 2026-04-08
"""
# break statement is used to exit a loop prematurely when a certain condition is met
cars = ["ok" , "ok" , "ok" , "faulty" , "ok" , "ok"]

for status in cars :
    if status == "faulty" : 
        print("this car is faulty")
        continue
    print(f"This car is {status}.")