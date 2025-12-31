


# print("hello world")#print function
# c="12345"
# len.c
# del(c)
# dir
# b=2
# a=5
# sum =b+a
# print(sum)



#sting ma function
# def greet_student(name): #function ko name huncha deff pachi 
#     print(f"Hello, {name}! welcome to python class.") #dipesh vaneko argumment ho !
#     return f'good day, {name}!' #function return vayena vani none aucha

# #result = greet_student("dipesh")
# name = 'dewansh'
# result =greet_student(name)
# print(result)


#list 
# def iterate_list(name: list) -> list:, #iterate every thing you can loop on
#     for value in name:
#         print(value)
#     return f"good day, {name}!."

# iterate_list([10])

# muni ko suru ko verion# def greet_name(name, grade):
# def greet_name(name=None, grade=None):
#     return f"my name is {name}.i read in class {grade}"
#     return 10
# print(greet_name(grade=10,name='hari'))

# mathi ko arko version # print(greet_name('hari',10))

# classwork related positional arguments and keywoard arguments

# task1
# create a small function to calculate the volume of cuboid

# def volume_cuboid (l,b,h):
#     return l*b*h
# print(type(volume_cuboid(l=2,b=3,h=4)))

# def rev(value = [1,2,3,4]): #parameters = :
#     return f"the value is {value[::-1]}"

# print(rev())

# repeat same message multiply n time using function 

# def rev_message():
#     n =10000
#     for i in range(1,n+1): # for i in chai for loop ho
#         print(i)
# rev_message()



#DAY 2 
#recursive function

# utility of recursive function
# a loop of chain repeated 

# fibonacci series

# def fibonacci(n):
#     if n <= 1:
#         return n # N KO VALUE RETURN HUNCHA
#     else:
#         return fibonacci(n-1) + fibonacci(n-2)
    
# print(fibonacci(5))

# TASK 1 
#Sum of natural number using recursive function

# def natural_number(n):
#     if n==1:
#         return n 
#     else:
#         return n +natural_number(n-1)
    
# print(natural_number(5))

# def name (i):
#     if i==0:
#         return i
#     print("dipesh")
#     name (i-1)
# name (5)

# From the list find the smallest number using recursion function

# numbers = [5, 2, 9, 1, 7]
# def smallest(lst):
#     if len(lst) == 1:
#         return lst[0]
#     else:
#      return min(lst[0], smallest(lst[1:]))
# print("Smallest number is:", smallest(numbers))

# Assignment 5: Recursive Logic & Problem Solving
# Task 1: Recursive Palindrome (String Slicing)
# Goal: Understand how recursion can "shrink" a problem from both ends simultaneously without using loops.
# The Problem: Given a string (e.g., "RACECAR" or "LEVEL"), write a recursive function to check if it is a palindrome.
# Logic: Compare the first and last characters of the string. If they match, call the function again on the "inner" part of the string (the substring with the first and last letters removed).
# Constraint: Do not use loops or the string reversal trick [::-1]
# Base Case: If the string has 0 or 1 characters, return True. If the first and last characters don't match at any point, return False.

# def recursive_palindrome(s):
    
#     if len(s) <= 1:
#         return "is pali"
#     else:
#         if s[0] ==s[-1]:
#             return recursive_palindrome(s[1:-1])
#         else:
#             return "is not pali"

# s = "racecar"
# print(recursive_palindrome(s))




# Task 2: Sum of Digits (Mathematical Recursion)
# Goal: Practice mathematical extraction using modulo % and floor division // in a recursive context.
# The Problem: Take an integer input from the user (e.g., 1234) and return the sum of its digits ($1 + 2 + 3 + 4 = 10$).
# Logic: Extract the last digit using % 10 and add it to the result of the function called on the remaining digits (found using // 10).
# Constraint: Do not convert the number to a string. Use only mathematical operations.
# Base Case: If the number is less than 10, the sum is simply the number itself.



# def sum_of_digit(n):
#     if n<10:
#         return n
#     else:
#         return (n%10) +sum_of_digit(n//10)

# n = int(input("Enter a number: "))
# print(sum_of_digit(n))



# #check if the year is leap year or not using recursive function 

# def leap_year(year):
#     if year % 400 == 0:
#         return "is a leap year  "
    
#     if year % 4 == 0:
#         return "is a leap year  "
    
#     if year % 100 == 0:
#         return print(leap_year(year+1))
# print(leap_year(2025))

