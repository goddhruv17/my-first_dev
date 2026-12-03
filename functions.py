#functions:-Reusable  Block of the statements that perform the specific task.
#how functions are created
#inbuilt functions, like
"""
print()
input()
boolean()
str()
len()
range
"""

#user defined functions

#defining a function
# def hello():
#     print("how are you")

# #calling a functions
# hello()

#return
# def hey():
#     return "WELL DONE" #return the value to the calling block

# a = hey() #calling blocks captures the value
# print(a)

# PARAMETERS & ARGUMENT

# def addition(a, b):  #you accept the parameters
#     print(a+b)

# addition(12,14) #you provides the value of arguments

# def sum(a,b):
#     return(a +b)

# sum(11,11)

# def palindrome(a):
#     rev = 0
#     copy = a
#     while a != 0:
#         rev = rev *10 + a%10
#         a = a//10

#     if copy == rev:
#         print(copy)

# for i in range(1,1000):
#     palindrome(i)

#PARAMETERS & ARGUMENT
#default parameters:-
# def hello(a = 20 , b = 10):
#     print(a + b)

# hello(40,40)

#default arguments
# def information(name, age, number):
#     print("hello your information is ")
#     print(name)
#     print(age)
#     print(number)

# information(number = 7415412783,name = "harsh", age = 25)
# information()

#print numbers from 1 - 30.
#you cannot use for and while loop 
#you cannot use print statement more than 1.

#recursion - a function calling function itself
# def numbers (n):
#     if n == 999:
#         return
#     print(n)
#     numbers(n+1)

# numbers(1)

# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     print("hello4")

# hello1()

# def numbers(n):
#     if n == 31:
#         return
#     numbers(n+1)
#     print(n)
# numbers(1)

# def persistence(n):
#     count= 0
#     while n >= 10:
#         last = 1
#         temp = n
#         while temp != 0:
#             digit = temp%10
#             last = last * digit
#             temp = temp//10
#         n = last
#         count += 1
#     return count
# print(persistence(999))



# num = int(input("Enter the number:"))
# while num >= 10:
#     last = 0
#     temp = num
#     while temp != 0:
#         digit = temp%10
#         last = last + digit
#         temp = temp//10
    
#     num = last
# print(last)