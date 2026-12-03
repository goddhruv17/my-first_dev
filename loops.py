#loops :-
#automating a task 

# a = range(1,10,1)

# for i in a:
#     print("hello world")


# for i in range(1,21,5):
#     print(i)

# a = range(10,81,1)
# for i in a:
#     print(i)

# for i in range(-52,40,1):
#     print

# for i in range(100,-101,-1):
#     print(i)

# n = int(input("tell your number :-"))

# for i in range(n, n*10+1,n):
#     print(i)

#take a input n print natural upto n

# n = int(input("enter your number :-"))

# for i in range(1,n+1):
#     print(i)

#take n and print  number from n -1.

# n = int(input("enter your number :-"))
# for i in range(n,0,-1):
#     print(i)

#take n as input print the sum of natural number till n

# a = 0
# a = a+1
# a = a+2
# print(a)

# n = int(input("enter a number :-"))
# sum = 0

# for i in range(1,n+1):
#     sum = sum + i
# print(sum)

#take input n and print the factorial

# n = int(input("enter your number:- "))
# fact = 1

# for i in range(1,n+1):
#     fact = fact * i

# print(fact)

#take n as input - print the factors of n

# a = int(input("enter your number :-"))

# for i in range(1,a+1):
#     if a%i == 0:
#         print(i)

#factor of a number :
# n = int(input("enter a number :-"))

# count = 0
# for i in range(1,n+1):
#     if n % i == 0:
#         count += 1

# print(f"factors of {n} are : {count}")

#Ques . check if a number is prime or not.

# n = int(input("enter a number :-"))

# count = 0
# for i in range(1,n+1):
#     if n % i == 0:
#         count += 1
# print(f"Factors of {n} are : {count}")

# if count == 2:
#     print(f"{n} is a prime number")
# else:
#     print(f"{n} is a composite number")

# n = int(input("enter a number :-"))

# # 1 and number itself are factors.
# for i in range(2,n):
#     if n % i == 0:
#         print(f"{n} is a composite number.")
#         break

# else:
#     print(f"{n} is a prime number.")

# name = "DhruvChaturVEDi"

# upper = 0
# lower = 0

# for i in name:
#     if i.isupper():
#         upper += 1
#     elif i.islower():
#         lower += 1

# print(f"upper case letter: {upper}")
# print(f"Lower case letters : {lower}")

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

# persistence(39)


# nums = [3,2,3,2,2,2,]
# d = {}
# for i in nums:
#     d[i] += 1

    
nums = [2,4,1,1,6,5]
class Solution:
    def findFinalValue(self, nums: list[int], original: int) -> int:

        while True:
            if_found = False
            for num in nums:
                if num == original:
                    original = original*2
                    if_found = True
                    break
            if if_found == False:
                break
        return original
        