# Example (N=4)
"""
*      *
**    **
***  ***
********
********
***  ***
**    **
*      *

"""
N = 4
# for i in range(1,N+1):
#     for j in range(1,i+1):
#         print("*",end =" ")
#     for k in range(1,2*N-2*i +1):
#         print(" ",end =" ")
#     for l in range(1,i+1):
#         print("*",end = " ")
#     print()

# for i in range(1,N+1):
#     for j in range(1,N-i+1+1):
#         print("*",end =" ")
#     for k in range(1,2*i-2 +1):
#         print(" ",end =" ")
#     for l in range(1,N-i+1+1):
#         print("*",end = " ")
#     print()


"""
Example (N = 5):
1 2
1 2 3
1 2 3 4 
1 2 3 4 5

"""
# N = 5
# for i in range(1,N+1):
#     for j in range (1,i+1):
#         print(j,end = " ")
#     print()


"""
Example (N=4)
1
2 3 
4 5 6 
7 8 9 10
"""
# N= 4
# num = 1
# for i in range(1)

"""
find the pair with the given sum
Find all pairs of element whose sum equals a given target.
Example:
input : [2,4,3,5,7,8]
output :
(2,8)
(3, 7)
"""

# arr = [2,4,3,5,7,8]
# target = 10
# n = len(arr)
# for i in range(n):
#     for j in range (i+1,n):
#         if (arr[i] + arr[j]) ==  target:
#             print(arr[i],arr[j])


# arr =[ 2,4,3,5,7,8]
# n = len(arr)
# target = 10
# for i in range(n):
#     for j in range(i,n):
#         if (arr[i] + arr[j]) == target:
#             print(arr[i],arr[j])

"""
Q :- Check whether a list is a sublist of another List
write a python program to check whether all elements of one list appear consecutively in another list.


"""
# arr = [10,20,30,40,50]
# n = len(arr)
# sub = [20,30,40]
# m = len(sub)

# for i in range(0,n-m+1):
#     if arr[i:i+m] == sub:
#         print("Sublist found") 
#         break
# else:
#     print("Sublist not found")

"""
Q. :- Merege two sorted Lists without using sort()

Write a python program 


"""

# arr1 = [1, 4, 7, 10]
# arr2 = [2, 3, 8, 9]
# i = 0
# j = 0
# n1 = len(arr1)
# n2 = len(arr2)
# ans = []
# while i<n1 and j<n2:
#     if arr1[i]<arr2[j]:
#         ans.append(arr1[i])
#         i += 1
#     else:
#         ans.append(arr2[j])
#         j += 1
# while i <n1:
#     ans.append(arr1[i])
#     i+=1
# while j < n2:
#     ans.append(arr2[j])
#     j+=1
# print(ans)


arr1 = [3,9,30,78,99]
arr2 = [4,6,31,45,68,89]
i = 0
j = 0
n1 = len(arr1)
n2 = len(arr2)
ans = []
while i<n1 and j<n2:
    if arr1[i] < arr2[j]:
        ans.append(arr1[i])
        i += 1
    else:
        ans.append(arr2[j])
        j += 1
while i<n1:
    ans.append(arr1[i])
    i += 1
while j<n2:
    ans.append(arr2[j])
    j += 1
print(ans)