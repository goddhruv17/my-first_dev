# Take an integer N as input and count how many numbers from 1 to N are divisible by 3.

# n = int(input("enter a number :-"))
# count = 0

# for i in range(1,n+1):
#     if i%3 == 0:
#         count += 1
# print(f"the count of numbers divisible by 3 are :-{count}")

#again
# n = int(input("enter a number :-"))
# count = 0
# for i in range (1,n+1):
#     if i%3 == 0:
#         count += 1
# print(f"the number from 1 to n divisible by 3 are :-{count}")

#again,

# n = int(input("enter a number :-"))
# count = 0
# for i in range (1,n+1):
#     if i%3 == 0:
#         count += 1
# print(f"total numbers which are divisible by 3 from 1 to n :-{count}")


#Q. :- take an integer 



# n = int(input("enter the number:-"))
# count = 0
# for i in range (1,n+1):
#     if i %3 ==0 and i %5==0:
#         count +=1

# print(f"count : {count}")

#Q.2 :- factorial of a number 




# n = int(input("enter the num :-"))
# fact = 1
# for i in range (1, n+1):
#     fact = fact*i
# print(f"{n}! is {fact}")


# n = int(input("enter the number :-"))
# fact = 1
# for i in range(1,n+1):
#     fact = fact*i
# print(f" {n} is {fact}")

#Q. :- check strong number



# n = int(input("enter the number :-"))
# temp = n
# sum = 0
# while n >0:
#     last = n%10
#     fact = 1
#     for i in range(1,last +1):
#         fact *= i

#     sum += fact
#     n = n//10
# if temp == sum:
#     print("strong number")
# else:
#     print("not a strong number")

# n = int(input("enter the number :-"))
# temp = n
# sum = 0
# while n>0:
#     last = n %10
#     fact = 1
#     for i in range(1,last+1):
#         fact*=i

#     sum +=fact
#     n = n//10
# if temp == sum:
#     print("strong number")
# else:
#     print("not a strong number")



# n = int(input("enter the number :-"))
# sum = 0
# for i in range(1,n+1):
#     if i %2 != 0:
#         sum+=i
# print(f"sum of odd number from 1 to {n} is {sum}")

"""
Q. 1 :- Rotate a List  to the right by K Positions
Write a python program to rotate a list to the right positions using a loop.

Example:
Input :
arr = [1,2,3,4,5]
k=2

Output:
[4,5,1,2,3]
"""

# arr = [1, 2, 3, 4, 5]
# k =2
# k = k%len(arr)
# for i in range(k):
#     last = arr.pop()
#     arr.insert(0,last)
# print(arr)

"""
Q:- Find all duplicate Elements

Write a python program to find all elements that appear more than once
 in a list. Print each duplicate elements only once.

Example :
Input ; [1, 2, 3, 2, 4, 5, 1]
Output : [1, 2]
"""
# arr = [1, 2, 3, 2, 4, 5, 1]
# n = len(arr)
# dup = []
# for i in range(n):
#     count = 1
#     for j in range(i+1, n):
#         if arr[i] == arr[j]:
#             count += 1
# if count>=2:
#     dup.append(arr[i])
# print(dup)

# n = int(input("enter the number :-"))
# for i in range(n):
#     print("hello world")

# n = int(input("enter the number :-"))
# for i in range(1,n+1):
#     print(i)

# n = int(input("enter the number :-"))
# for i in range(n, 0,-1):
#     print(i)

# n = int (input("enter the number :-"))
# for i in range(n,(n*10)+1,n):
#     print(i)

# sum = 0
# n = int(input("enter the number:-"))
# for i in range(1,n+1):
#     sum = sum+i
# print(sum)

# sum = 0
# n = int(input("enter the number:-"))
# for i in range(1,n+1):
#     sum += i
# print(sum)

# sum = 0
# n = int(input("enter the number :-"))
# for i in range(1, n+1):
#     sum += i
# print(sum)


# fact = 1
# n = int(input("enter the number :-"))
# for i in range(1, n+1):
#     fact *= i
# print(fact)

# fact = 1
# n = int(input("enter the number :-"))
# for i in range(1,n+1):
#     fact *= i
# print(fact)

# even_sum = 0
# odd_sum = 0
# n = int(input("enter the number:-"))
# for i in range(1, n+1):
#     if i%2 == 0:
#         even_sum += i
#     else:
#         odd_sum += i
# print(f" Even Sum = {even_sum} and Odd Sum = {odd_sum}")

# n = int(input("enter the number :-"))
# for i in range(1,n+1):
#     if n%i == 0:
#         print(i,end = " ")



n = int(input("enter the number:-"))
total = 0
for i in range(1, n):
    if n%i == 0:
        total += i
if total == n:
    print("perfect number")
    
else:
    print("Not a perfect number")





# n = int(input("enter the number:-"))
# sum = 0
# temp = n
# while n>0:
#     last = n%10
#     fact = 1
#     for i in range (1, n+1):
#         fact *= i
    
#     sum += fact
#     n = n//10
# if temp == sum:
#     print("strong number")
# else:
#     print("not a strong number")

