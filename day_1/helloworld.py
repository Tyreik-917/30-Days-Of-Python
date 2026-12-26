import sys
# Q1. Check the python version you are using
print(sys.version)

"""
Q2. Open the python interactive shell and do the following operations. The operands are 3 and 4.
addition(+)
subtraction(-)
multiplication(*)
modulus(%)
division(/)
exponential(**)
floor division operator(//)
""" 

print(3+4)
print(3-4)
print(3*4)
print(3%4)
print(3/4)
print(3**4)
print(3//4)

"""
Q3. Write strings on the python interactive shell. The strings are the following:
Your name
Your family name
Your country
I am enjoying 30 days of python
"""

print("Tyreik")
print("Rogers Family")
print("USA")
print("I am enjoying 30 days of python")

"""
Q4. Check the data types of the following data:
10
9.8
3.14
4 - 4j
['Asabeneh', 'Python', 'Finland']
Your name
Your family name
Your country
"""

print(type(10))
print(type(9.8))
print(type(3.14))
print(type(4 - 4j))
print(type(['Asabeneh', 'Python', 'Finland']))
print(type("Tyreik"))
print(type("Rogers Family"))
print(type("USA"))

# Exercise 3

#1. Write an example for different Python data types such as Number(Integer, Float, Complex), String, Boolean, List, Tuple, Set and Dictionary.

print(type(100)) #int
print(type(10.3)) #float
print(type(2 + 3j)) #complex
print(type("Hello World!")) #string
print(type(True)) #boolean
print(type([1,3,"Hello"])) #list
print(type(tuple([1,2,3,4]))) #tuple
print(type(set([4,7,2,5,1]))) #set
print(type({'name':"Tyreik", 'age':21, 'grade':"SSS", 'gender':"male"})) #dictionary

# 2. Find an Euclidean distance between (2, 3) and (10, 8)

print(((3-2)**2) + ((8-10)**2))