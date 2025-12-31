# # high order function
# # function that takes other function as argument


# # def add(x,y):
# #     return x+y

# # def subtract (x,y):
# #     return x-y

# # def multiply (x,y):
# #     return x*y

# # def calculator (func,x,y):
# #     return func(x,y)

# # print(calculator(add,2,3))

# # value hold by higher other function
# # def value_holding_calculator(func):
# #     def addition(x,y):
# #         return x+y

# # def logger (func):
# #     def wrapper(*args, **kwargs):
# #         print(f"Function {func.__name__} is called with arguments {args} and {kwargs} ")
# #         result=func(*args, **kwargs)
# #         print(f"Function {func.__name__}returned {result}")
# #         return result
# #     return wrapper

# # def divide(x,y):
# #     return x/y 

# # #normal function calll
# # divide(10,2)


# # #function as variable

# # divide


# # logger_function = logger(divide)
# # print(logger_function.__name__)
# # print(logger_function(10,2))


# # #task 1 

# # def logger(func):
# #     def wrapper(*args, **kwargs):
# #         print(f"Function {func.__name__} is called with arguments {args}and{kwargs}")
# #         result = func(*args,**kwargs)
# #         print(f"Function {func.__name__} returned {result}")
# #         return result 
# #     return wrapper 
# # @logger 
# # def rev_string(dewansh):
# #     return dewansh[::-1]

# # print (rev_string('dewansh'))


# # def multiplier(factor):
# #     def multiply_by_factor(number):
# #         return number*factor
# #     return multiply_by_factor

# # multiplier_value = multiplier(3)
# # print(multiplier_value.__name__)
# # print(type(multiplier_value))
# # result = multiplier_value(10)
# # print(result)




# # Build in higher function
# # build in higher order function map,filter,reduce 

# # def square(num):
# #     return num**2
# # numbers = [1,2,3,4,5]

# # squared_numbers = map(square,numbers)

# # print(squared_numbers)

# # print(list(squared_numbers))

# # task 2
# # use map to find even numbers

# # def even (num):
# #     if num%2==0:
# #         return True
# #     else:
# #         return False
# # numbers = [1,2,3,4,5]

# # even_numbers = map(even, numbers)

# # print(list(even_numbers))

# # using mapping turn all the sting into upper case and return them in list

# #task 2
# # def name(wrd):
# #     return wrd.upper()
# # string = [ "ram","hari","shyam","kam"]
# # upper_string = map(name,string)
# # print(upper_string)
# # print(list(upper_string))

# #task 3
# # find the sum of each nested list and return true or false if sum is greater than 10 using map function

# def hello(er):
#     if sum (er)>10:
#         return True
#     else:
#         return False
# NUMBER_LIST =[[1,2,3],[4,5],[6,7,8]]

# NUMBER_LIST = map(hello,NUMBER_LIST)
# print(list(NUMBER_LIST))

#filter function 

# def is_even (num):
#     return num % 2 ==0

# numbers = [1,2,3,4,5,6]

# even_numbers = filter(is_even, numbers)
# print(list(even_numbers))

# #filter ot the words which have length greater than 3
# def filteri(string):
#     if len(string)<4:
#         return True
#     else:
#         return False

# number = ["sami", "dada", "dadagang"]
# length_greater = filter(filteri, number)
# print(list(length_greater))

# filter out the dictionary items based on some conditions like 'name' key length greater than 3

# data =[
#     {'name': 'alice','age': 30},
#     {'name': 'bob','age': 25},
#     { 'name': 'catherine','age': 28}]

# def name_length (item):
#     return len (item['name'])>5

# filtered_data = filter(name_length,data)
# print(list(filtered_data))

# reduce function
from functools import reduce

def add (x,y):
    return x + y

numbers = [1,2,3,4,5]
sum_of_numbers = reduce(add,numbers)
print(sum_of_numbers)


# find the maximum numbers from the list using reduce function

def add(x,y):
    if x>y:
        return x
    else:
        return y 

numbers = [1,2,3,4,5,6,7,8,9]
sum_of_numbers = reduce(add,numbers)
print(sum_of_numbers)
    