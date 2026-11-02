#Q :- Print list elements in reverse order
# Print thr list using the two pointer approach.


# arr = [10,20,30,40,50]
# n = len (arr)
# mid = n//2
# for i in range(mid):
#     arr[i],arr[n-i-1] = arr[n-i-1],arr[i]

# print(arr)

#


# arr = [10,-5,70,-4,-8,90,88]
# print("positive")
# for elem in arr:
#     if elem>0:
#         print(elem)

# print("negative")
# for elem in arr:
#     if elem<0:
#         print(elem)


# Mean of the List elements
#calculate the average of all elements in list

# list = [10,20,30,40]
# n = len(list)
# sum = 0

# for elem in list:
#     sum+=elem
# print(f"mean is {sum/n} ")

# Find the greatest element and  print its index

# arr = [10,98,667,988,66,11]
# max = arr[0]
# index = 0
# for i in range(1,len(arr)):
#     elem = arr[i]
#     if elem > max:
#         max = elem
#         index = i

# print(f"max is {max} at index{index}")


# for i in range(5):
#     for j in range(5):
#         print("*", end = " ")
#     print()


#Example (N = 5):
# *
# * *
# * * *
# * * * * 
# * * * * *

# N = 5
# for i in range (1,N+1):
#     for j in range(1,i+1):
#         print("*",end = " ")
#     print()

# N = 5
# for i in range (1,N+1):
#     for j in range(1,N-i+1+1):
#         print("*",end = " ")
#     print()

# Find the missing number 

# A list contains number from 1 to N , but one number id missing . write a program to find a missing number


# arr = [1,2,4,5]
# n = len(arr)
# og_n = n+1
# og_sum = ((og_n)*(og_n+1))//2
# real_sum = 0
# for elem in arr:
#     real_sum += elem

# missing = og_sum - real_sum
# print(missing)


"""
check whether a list is shorted or not

check if the list elements are arranged in ascending order

"""

# arr = [10,20,30,40,50]
# is_sorted = True
# n = len(arr)
# for i in range(0,n-1):
#     if arr[i] > arr[i+1]:
#         is_sorted = False
#         break

# if is_sorted:
#     print("list is sorted")
# else:
#     print("list is un sorted")


"""
palindrome List
check whether the list reads the same from front and back.

"""
# arr = [2 , 3, 15, 3, 2]
# n = len (arr)
# is_palindrome = True
# for i in range(n//2):
#     if arr[i] != arr[n-i-1]:
#         is_palindrome = False
#         break

# if is_palindrome:
#     print(" list is palindrome")
# else:
#     print("list is not palindrome")

"""
print this pattern

* * * * *
* * * *
* * *
* *
* 
"""

# N=5
# for i in range(1,N+1):
#     for j in range(1,N-i+1+1):
#         print("*", end = " ")
#     print()

# N = 5
# for i in range(N,0,-1):
#     for j in range (i):
#         print('*',end = " ")
#     print()


"""
Example (N = 5)
     *****
     *****
     *****
     *****
     *****
"""

# N = 5
# for i in range(1,N+1):
#     for j in range(1,N+1):
#         print (" ",end = " ")
#     for k in range(1,N+1):
#         print("*", end = " ")
#     print()


"""
Example (N = 5)

*****
 *****
  *****
   *****
    *****

"""

# N = 5
# for i in range(1,N+1):
#     for j in range(1,i+1):
#         print(" ",end =" ")
#     for k in range(1,N+1):
#         print("*",end = " ")
#     print()

"""
Example (N=5)

     *****
    *****
   *****
  *****
 ****** 

"""

# N=5
# for i in range(1,N+1):
#     for j in range(1,N-i+1+1):
#         print(" ", end = " ")
#     for k in range(1,N+1):
#         print("*",end = " ")
#     print()

"""
Example (N=5)

*****
 *****
  *****
   *****
    *****
   *****
  *****
 *****
 *****

 """

# N = 5
# for i in range(1,N+1 )and ( 1,N-1):
#     for j in range(1,N-i+1 +1) and( 1,N-i ):
#         print(" ",end = " ")
#     for k in range(1,N+1) and( 1,N+1):
#         print("*",end =" ")
#     print()
"""



"""
# BUBBLE SORT

# arr = [64,34,25,12,22,11,9]
# n = len(arr)

# for i in range(n):
#     for j in range (n-i-1):
#         if arr[j] > arr[j+1]:
#             arr[j],arr[j+1] = arr[j+1],arr[j]
            
# print(arr)  

# arr = [12,2,65,45,31,3]
# i = 0
# while i < len(arr)-1:
#      if arr[i] > arr[i+1]:
#           arr[i],arr[i+1] = arr[i+1],arr[i]
#           i += 1
# print(arr)


