"""
file :- Function&return_value.py
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate a function in Python
Author: Shubham Khedkar
Date: 2026-09-04
"""

#Create a function in 

cars = [
    {"name" : "Ford" , "Model" : "Fiesta" , "mpg" : 30},
    {"name" : "Toyota" , "Model" : "Corolla" , "mpg" : 35},
    {"name" : "Honda" , "Model" : "Civic" , "mpg" : 32},
    {"name" : "Chevrolet" , "Model" : "Cruze" , "mpg" : 28},
]

def calculate_mpg(car):
    mpg = car["mpg"]
    return mpg
def car_name(car):
    name = f"{car['name']} {car['Model']}"
    return name

def print_car_info(car):
    name = car_name(car)
    mpg = calculate_mpg(car)
    return f"{name} has a mileage of {mpg} miles per gallon."
for car in cars:
    print(print_car_info(car))