"""
Data types:
1. Numbers (int, float,complex)
2. strings ("abc)


3. Boolean (True, False)
"""

#Data structures
"""
List
1. square brackets -> List[]
2. Heterogenous Data structures(a list can store different types of data types together)
3. List allows storing duplicates values.
4. List are ordered - because they have indexing 
and indexing start from zero.
5. List are mutable -> we can change any value anytime and anywhere.
"""

#Marks = [] empty list
# marks = [39,76,88,99,29, "Abhishek", 3.14,True, 2+3j]
# print(marks[1:6])

# marks = [80,78,80,90,"Dhruv", 3.14]
# marks[3] = "ModiJi"
# print(marks)



#Traversing
# a = [10,20,30,40,50]
# for i in a:
#     print (i)


#agar kisi keyword k aage "." nahi laga that is a function
#agar "." laga h toh METHOD

#METHO

#1.  .append()

# marks  = [10,20,30,40,50]
# marks.append(90) 
# print(marks)

#2.  .extend()

# marks  = [10,20,30,40,50]
# marks.append(90)
# marks2 = [70,80,90]
# marks2.extend(marks)
# print(marks2)


#3.  .insert(index, value)

# marks  = [10,20,30,40,50]
# marks.insert(2,66)
# marks2 = [70,80,90]
# marks2.extend(marks)
# marks2.insert(4,99)
# print(marks2)

#print all numbers ending with 7 from 1 to N
#take an integer N as input and print all numbers from 1 to N that end with digit 7


#write a function of this code and return me list
# def numbers_ending_with_7(n):
#     result = []
#     for i in range(1,n+1):
#         if i %10 == 7:
#             result.append(i)
#     return result        

# n = int(input("enter the number :-"))
# print(numbers_ending_with_7(n))
# m = int(input("enter the number :-"))
# print(numbers_ending_with_7(m))

# def numbers_ending_with_6(n):
#     result = []
#     for i in range(1,n+1):
#         if i%10==6:
#             result.append(i)
#     return result
# n = int(input("enter the number :-"))
# print(numbers_ending_with_6(n))

#Q. :- check Harshad (Niven) Number
#take an integer N as input and check wheather it is harshad number or not 
#Harshad number :- 


# n = int(input("enter the number :-"))
# temp = n
# sum = 0
# while n >0:
#     digit = n%10 
#     sum += digit
#     n//=10
# if temp%sum == 0:
#     print("Harshad number")
# else:
#     print("Not Harshad number")



#4. :- .remove() ->remove any value from the list
# a = [10,20,30,40,50]
# a.remove(10)
# print(a)

# a= [10,20,30,40,10, 50]
# a.remove(10)
# print(a)

#5. :-   .pop() -> remove any value basis on the index

# a = [10,20,30,40,50]
# a.pop(3)
# print(a)

#6. :-  .clear() -> removes every element and gives empty list

# a = [10,20,30,40,50]
# a.clear()
# print(a)

#7. :-   .del  -> removes list from the memory
# a = [10,20,30,40,50]
# del a
# print(marks)
# print(a)

"""
Shallow copy
"""
# a = [10,20,30,40,50]
# b = a.copy() #Deep copy
# b[3 ] =100
# print(a)
# print(b)

# l = [10,20,30,40,50,60,70,80]
# for i in l:
#     print(len(i))

# l = [10,20,30,40,50,60,70,80]
# for i in range(len(l)):
#     print(i,l[i])

# l = [10,20,30,40,50,60,70,80]
# for i in range ((len(l)-1),-1,-1):
#     print(i,l[i])

# l = [10,20,30,40,50,60,70,80]
# l2 = []
# for i in range(len(l)-1,-1,-1):
#     l2.append(l[i])
# print(l2)


# l = [10,20,30,40,50,60,70,80]
# l2 = []
# for i in range(len(l)-1,-1,-1):
#     l2.insert(len(l2),l[i])
# print(l2)

