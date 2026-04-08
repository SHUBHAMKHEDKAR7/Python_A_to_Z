"""
Program Title : FUNDAMENTALS OF PYTHON
Aim: To demonstrate a comprehension operation
Author: Shubham Khedkar
Date: 2026-04-08
"""
# comprehension is a concise way to create lists, dictionaries, or sets based on existing iterables
friends_ages = [13 , 20 , 22 , 19 , 50]
age_strings = {f"My friend age is {age} year old" for age in friends_ages}
print(age_strings)
print("\n")
