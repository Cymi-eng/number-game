# Built in function ,mathematical function ,user defined function

#user Defined functions 
# def welcome ():
#     print ("welcome to our second Python class")

# welcome() 

# def add_two(a, b):
#     return a/b

# print (add_two(12, 6))

# #Mathematical Functions 
# import math 

# #Area of a circle - pi * r * r
# r = 7
# area = math.pi * r * r
# print(area)

# # // - floor - math module 

# import math 
# a = 9.056

# result = math.ceil(a)

# print(result)

# def area (l, w):
#     return l*w

# print (area(9,10))

# import random 

# num = random.random()

# print (num)
# import random 

# num = random.random()

# print (num)

# import random 

# num = random.randint(1,5000)

# print (num)

# rps_choices = ("Rock", "paper", "scissors")

# rps_choice = random.choice(rps_choices)

# print(rps_choice)

# import random
# import math

# distance = random.randint(50, 150)
# weather = [ "Rainy", "Snowy", "Sunny"]

# weather2 = random.choice(weather)
# speed = 100

# if weather == "Sunny":
#     multiplier = 1.0
# elif weather == "Rainy":
#     multiplier = 1.5
# else:
#     multiplier = 3.0

# travel_time = (distance / speed) * multiplier
# eta = math.ceil(travel_time)

# print("Estimated Time of Arrival: ", eta,"Hrs")
# print("Distance: ", distance,"km")
# print("Weather: ", weather2)


# #built in functions
# numbers = [12, 45, 108, 720]

# print(max(numbers))


# #Mathematical functions
# import math

# result = math.sqrt(25)

# print(result)

# #factorial 
# import math

# print(math.factorial(5))

# #fabs(gives a positive value )
# import math

# print(math.fabs(-10))


# #user defined functions
# def student(name, course):
#     print("Name:", name)
#     print("Course:", course)

# student("Cymi", "software engineering")



# #Random module - random.shuffle() mixes up the order of items in a list randomly.

# import random

# numbers = [1, 2, 3, 4, 5]

# random.shuffle(numbers)

# print(numbers)


# #A void function is a function that does not return a value. 
# # It performs a task, such as printing information, 
# # but does not send any result back to the caller.

# def greet():
#     print("Welcome to Python!")

# greet()


# #A fruitful function is a function that 
# # returns a value using the return keyword.

# def add(a, b):
#     return a + b

# result = add(5, 3)
# print(result)

# def square(x):
#     return x ** 2

# print(square(8))

# square_of_a_number = lambda a:a ** 2

# print(square_of_a_number(4))

# area = lambda l,w: l * w

# print (area(12,2))

# a = 100
# if a > 10:
#     print("Greater")
# else:
#     print("Lesser")
# checking_greater = lambda a:"Greater" if a >10 else "Lesser"

# print(checking_greater(9))


# def factorial(n):
#     if n == 1:
#         return 1
#     else:
#         #5! -5 x 4!
#         #4! -4 x 3!
#         return n * factorial(n-1)
    
# print(factorial(3))

# def fibonnaci(n):
#     if n<=1:
#         return n 
#     else:
#         return fibonnaci(n-1) + fibonnaci(n-2)
# print (fibonnaci(7))

# try:

#     age  = int(input("Enter your age:"))
#     print(age)
# except: 
#     print("Enter your age in numbers eg.50")

# import statistics 

# nums = [1,2,3,4]

# result = statistics.mean(nums)

# print(result)

# import datetime

# date_now = datetime.datetime.now()

# print(date_now)

# age = 173

# if age >=18 and age<=70:
#     print("Adult")
# elif age > 70 and age<=100:
#     print("senior citizen")
# elif age > 100:
#     print("Blessed of the Lord")
# else:
#     print("minor")


# rows = int(input("Enter the number of rows: "))

# for i in range(1, rows + 1):
#     print("*" * i)

# fruits = ["oranges","mangoes","apples"]

# for fruit in fruits:
#     print(fruit)


# for num in range(1,10,3):
#     print(num)

# while loop
# num = 1

# while num <=10:
#     print(num)
#     num = num +1

# #Nested Loops
# for i in range (1,11):
#     for j in range (1,11):
#         print (f"{i} x {j} = {i*j}")
#     print()

# for row in range(1,8):
#     for i in range(1,row):
#         print("*", end='')
#     print()

# strings 
# concatenation- joining two or more strings together
# string_1 = "cymi"

# string_2 ="world"

# string_3 = string_1 + " " + string_2

# # print (string_3)

# substring = string_1[2:]
# print(substring)

# string_1 = " hello world "

# print (string_1.split())# upper,lower,title,strip

# print(len(string_1))

# name = "Ian"
# age = 34

# print ("My name is {name} and i am {age} years old "):

# # python program to reverse a string
# s = "software"

# stack = list(s)
# i = ""

# while stack:
#     i += stack.pop()
# print(i)

# file = open ("example.txt","w")

# lines = ['Line 1\n' "Line 2 \n Line 3\n"]

# file.writelines(lines)

# file.close()


# with open ("school.txt", "w") as file:
#     file.write("welcome to our school")

# import csv

# data = [
#    ["Name", "Age", "Occupation"],
#    ["Alice", 30, "Engineer"],
#    ["Bob", 25, "Designer"],
#    ["Mark", 26, "Developer"],
#    ["Mary", 20, "Model"],
#    ["Tyler", 35, "Architect"],
# ]

# with open("data.csv", "w") as file:
#     writer = csv.writer(file)
#     writer.writerows(data)

# fruits = ["oranges", "apples", "cherries"]

# fruits[0]= "bananas"#updating an element

# fruits.append("berries")# adding on to the list

# fruits.insert(3,"kiwis")

# print(fruits)

# fruits.remove("apples")# removing an element
# print(fruits)

# fruits.pop()# removes last element
# print(fruits)

# more_fruits = ["grapes", "mangoes", "passion"]
# fruits.extend(more_fruits)

# print(fruits)

# print(len(fruits))

# fruits.sort
# print(fruits)

# fruits.reverse()
# print(fruits)

# print(fruits.index("grapes"))

# print("grapes" in fruits)

# squares = []

# for num in range (5):
#     square = num**2
#     squares.append(square)
# print(squares)

# squares = [n**2 for n in range(5)]

# a = [10,50,70,478,36]
# res= max(a)

# print (res)

# a = [1, 2, 3, 4, 5]

# start = 0
# end = len(a) - 1

# Swap elements until start index crosses end index
# while start < end:
#     a[start], a[end] = a[end], a[start]  
#     start += 1 
#     end -= 1  
# print(a)


# num =-8
# if num >=0:
#     if num == 0:
#         print ("zero")
#     else:
#         print("positive number")
# else:
#     print("Negative number")

# def area (w, l):
#     return w*l

# print (area(6,10))

tuple_1 = ("Evans", "Roy", "Mercy", "Evans")
tuple_2 = (1,2,3)
print(tuple_1 + tuple_2)
print(tuple_2 * 4)
print("Roy" in tuple_1)
print(len(tuple_1))
print(tuple_1.count("Evans"))
print(tuple_1.index("Evans"))

for elem in tuple_1:
    print(elem)

tuple_1 = ("Evans", "Roy", "Mercy", "Evans")
a,b,c,d = tuple_1
print(b)
print(type(tuple_1))
list_1 = list(tuple_1)
print(type(list_1))
list_1[0] = "Leah"
print(list_1)
tuple_2 = tuple(list_1)
print(tuple_2)
print(type(tuple_2))