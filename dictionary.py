"""
DICTIONARY
1. Dictionary is annoted by {curly bracket}
2. Dictionary are the combination of multiple 
keys:values
3. Dict are mutable
4. 4. Dict are Heterogenous.
5. In Dict KEYS will be  UNIQUE but VALUES can be DUPLICATE.
6. Dictionaries are ordered

"""

# d = {1:10, 2:20, 3:30}
# d[3] = 100
# d[4] = 90 #creating new key: value  pair which never exists

# print(d)




# info = {
#     "key" : "value",
#     "name" : "dhruv chaturvedi",
#     "learning" : "coding",
#     "age" : 20,
#     "is_adult" : True,
#     "marks" : 97.3,
# }

# print(info)

# d = {1:10, 2:20, 3:30 ,2:100}

# print(d)

# d = {1:10, 2:20, 3:30}
# for i in d: # i-> 1
#     print(i,d[i]),#1,d[1]

#Q.1
# info = {"name" : "Dhruv", "age":20, "city":"Bhopal"}
# print(info)

#Q.2 :-
# info = {"name" : "rahul", "age":20, "city": "bhopal"}
# print(info["name"])

# info = { "name": "dhruv", "age":20,"city":"bhopal"}
# print(info["name"])

# info = {"name":"Dhruv", "age":20, "city": "Bhopal",}
# info["course"] = "python"
# print(info)

# info = {"name":"Dhruv", "age":20, "city": "Bhopal","age":21}
# info["course"] = "python"
# info.pop("city")
# print(info)

# info = {"name":"Dhruv", "age":20, "city": "Bhopal","age":21}
# info["course"] = "python"
# if "age" in info:
#     print("key exists")
# else:
#     print("key doesnot exists")


#Q.7 :-
# info = {"name" : "dhruv", "age":20, "city": "bhopal"}
# for keys in info:
#     print(keys)

# d = {"name":"dhruv", "age": 20,"city":"bhopal"}
# for val in d :
#     print (d.values())

# d = {"name":"dhruv", "age": 20,"city":"bhopal"}
# for val in d :
#     print (d[val])
# 
# d = {"name":"dhruv", "age": 20,"city":"bhopal"}
# for val in d :
#     print (val,d[val])


# METHOD in DICTIONARY

#1,  .keys()
# d = {"name":"dhruv", "age": 20,"city":"bhopal"}
# print(d.keys())


#2,  .values()
# print(d.values())

#3.   .items() -> gives both keys and values
# print(d.items())

#4,   .pop()  -> Key and remove both keys and values
# d.pop("name")
# print(d)

#5,   ,get()  -> agar keys present hai in dictionary so we will get value
#  for that key either wise NONE or  ANY MESSAGE

# d = {1:10, 2:20, 3:30, 4:40}
#    .get()
# print(d.get(5, "not found"))

#6,  .update()-> merge two dictionaries

# a = {1:10, 2:20, 3:30, 4:40}
# b = {5:50, 6:60, 7:70, 8:80}
# a.update(b)
# print(a)

# Que :- print keys

# d = {"ravi":70, "abhishek":33, "rohan":12}
#METHOD 1
# print(d.keys())

#METHOD 2
# for i in d:
#     print(i)

#Ques :-2 Find the total of marks without using sum()
# total =0
# for i in d:
#     total = total+d[i]
# print(total)

#METHOD 2:-

# Q.3
# d ={"ravi" :70, "abhishek":88, "rohan":12}
# for name, marks in d.items():
#     if marks >= 50:
#         print(name)

#Q. 4
# d ={"ravi" :70, "abhishek":88, "rohan":12}
# highest = 0
# top =0
# for name, marks in d.items():
#     if marks > highest:
#         highest = marks
#         top = name
# print(top, highest)

# d ={"ravi" :70, "abhishek":88, "rohan":12}
# bonus = 5 #for every students
# for i in d.values():
#     print(i +bonus)

# d ={"ravi" :70, "abhishek":88, "rohan":12}
# for i in d:
#     d[i] = d[i] +5
# print(d[i])

# dic1 = {"a":10}
# dic2 = {"a":10,"b":20}
# dic1.update(dic2)
# print(dic1)
# for i in dic2:
#     if i in dic1:
#         dic2[i] += dic1[i]
# print(dic2)

nums = [12, 35, 1, 10, 34, 1]
lar = 0
sec_lar = 0
n = len(nums)
for i in nums:
    if i>=lar:
        lar = i
    for j in range(2,n+1):
        if 

