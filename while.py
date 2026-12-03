"""
FOR LOOP
Kaha se jana hai -> kaha tak jana hai -> kaise jana hai
1 -50
"""

"""
WHILE LOOP
Kaha se jana hai -> kab tak jana hai -> kaise jana hai

while jab tak yeh condition true hai:
    tab tak yeh code chalega.
"""

#1 :- 1 - 50 tak print krna hai using while loop:

# i = 1
# while i <= 50:
#     print(i)
#     i = i + 1

#2 :- 10 -1  tak jana hai

# i = 10
# while i >= 1:
#     print(i)
#     i = i - 1

#Q.3 :- user se paasword mangte rho jb tak shi paasword "Dhruv17" na mil jaye

# password = ""
# while password != "Dhruv17":
#     password = input("Enter your password :-")
# print(" Access Granted")

#Q.3 :- print table of any number which user gives using while loop

# n = int(input("enter your number :-"))
# i = 1
# while i <= 10:
#     print(n *i)
#     i = i+1


#Q.4 :- print even numbers from 2 to 20
# i = 2
# while i <= 20:
#     print(i)
#     i = i+2

# #add them:

# i = 4
# sum = 0
# while i <= 20:
#     sum = sum + i
#     print(i)
#     i = i+2
# print(f"sum of even numbers from 2 to 20 is {sum}")

#Q. 4 :- Print a number in reverse order
#1234 -> 4321

#use of operator:
# % -> for printing last digit 
# // ->  last digit permanent remove ho jayegi

# n = 1234
# a = 0
# while n != 0:
#     last = n%10
#     n = n// 10
#     a = a*10 + last
# print (f"the reverse order of the number 1234 is {a}")

#solve again

# n = 54321
# a = 0
# while n != 0:
#     last = n%10
#     n = n//10
#     a = a*10 + last
# print (f"the reverse order of the number 54321 is {a}")

#number kitne digit ka h
# n =54321
# a = 0
# count = 0
# while n != 0:
#     last = n%10
#     a = a*10 + last
#     n = n//10
#     count += 1
# print (f"the count of the number 54321 is {count}")




"""
Q.1 :-given number is armstrong or not
Q.2 :- given number is palindrome or not
"""

#given number is armstrong or not

# n = 153
# length = len(str(n))
# sum = 0
# temp = n #temp = 153


# while n > 0:
#     last = n % 10
#     sum = sum + last**length
#     n = n // 10
# if sum == temp:
#     print("Armstrong number")
# else:
#     print("Not Armstrong number")

# n = 12345
# a = 0
# while n >0:
#     last = n%10
#     n = n//10
#     a = a*10 + last
# print(f"the reverse order of the number is {a}  ")

#solve again
# n = 123456789
# a = 0
# while n > 0:
#     last = n %10
#     n = n//10
#     a = a*10 +last
# print(a)

# n = 1234
# a = 0
# while n >0:
#     last = n%10
#     n = n//10
#     a = a*10 + last
# print(a)

# n = 456768
# a = 0
# while n >10:
#     last = n%10
#     n= n//10
#     a = a*10 + last
# print(a)

# n = 876543
# a = 0
# while n >0:
#     last = n % 10
#     n = n//10
#     a = a*10 + last
# print(a)

# n = 7899
# a = 0
# while n>0:
#     last = n %10
#     n = n//10
#     a = a*10 +last
# print(a)

# n = 121
# temp = n
# a = 0
# while n>0:
#     last = n%10
#     n = n//10
#     a = a*10 +last
# if a == temp:
#     print("palindrome")  
# else:
#     print("not palindrome")

# n = 1234
# temp = n 
# a = 0
# while n >0:
#     last = n%10
#     n = n//10
#     a = a*10 +last
# if temp == a:
#     print("palindrome")
# else:
#     print("not palindrome")

# a = int(input("enter the number:-"))
# rev = 0
# copy = a 
# while a != 0:
#     rev = rev * 10 + a%10
#     a = a//10

# if copy == rev:
#     print("palindrome")
# else:
#     print("not palindrome")

#Q.:- print fibonacci series up to N terms
#Take an integer N as input and print the first N terms of fibonacci series 
#in fibonacci series ,, each number is the sum of the previous two numbers (start with 0 , 1).

# n = int(input("enter the number :-"))
# a = 0
# b = 1
# for i in range(n):
#     print(a)
#     c = a+b
#     a = b
#     b = c

#again

# n = int(input("enter the number :-"))
# a = 0
# b = 1
# for i in range(n):
#     print(a)
#     c = a +b
#     a = b
#     b = c

#again
# n = int(input("enter the number :-"))
# a = 0
# b = 1
# for i in range(n):
#     print(a, end =" ")
#     c = a+b
#     a = b
#     b = c

#Q. :- Count vowels in the string 
# Take a string as input and count how many vowels (a , e , i , o , u) are present in it 
# check both lower case and uppercase
#vowels without using any string function,

# text = input("enter the text:-")
# count = 0
# for ch in text:
#     if ch in "aeiouAEIOU":
#         count+=1
# print(f"total vowels : {count}")

#Q.:-Count occurence of a character in a string 
#take a string and a target character as input from the user , count how many times that character appears 
#in the string using a loop
#3(Do not use any inbuilt function)

# text = input("enter the string :-")
# target = input("enter the target:-")
# count = 0
# for ch in text:
#     if ch == target:
#         count+=1
# print(count)

# i = 1
# while i <= 100:
#     print(i)
#     i +=1

# for i in range(1,101,1):
#     print(i)

# i = 100
# while i >=1:
#     print(i)
#     i -=1

# n = int(input("enter the number :-"))
# i = 1
# while i<=10:
#     print(i*n)
#     i +=1

# n = int(input("enter the number :-"))
# for i in range(1,11,1):
#     print(i*n)

# nums = [1,4,9,16,25,36,49,64,81.100]


# i=1
# while i<=10:
#     print(i*i)
#     i+=1

# nums = [1,4,6,9,16,25,36,49,64,81,100]
# idx = 0
# while idx <len(nums):
#     print (nums[idx])
#     idx+=1


#TRAVERSE
# heroes = ["ironman","batman","captain america", "dr strange"]
# idx = 0
# while idx<len(heroes):
#     print(heroes[idx])
#     idx+=1

# result = 0
# n = 1
# last = 0
# while result <= 20:
#     result += n
#     last = n
#     n += 1
    
# print(result)
# print(last)
# return calculate_sum()

