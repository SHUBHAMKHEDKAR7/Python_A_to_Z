"""
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate a  comprehension operation
Author: Shubham Khedkar
Date: 2026-04-08
"""
# comprehension is a concise way to create lists, dictionaries, or sets based on existing iterables

#whithout comprehension
numbers = [0 , 1 , 2 , 3 , 4 , 5]
doubled_numbers = []
for number in numbers :
    doubled_numbers.append(number * 2)
print(doubled_numbers)

print("\n")
#with comprehension

numbers = [0 , 1 , 2 , 3 , 4 , 5]
doubled_numbers = [number * 2 for number in numbers]
print(doubled_numbers)