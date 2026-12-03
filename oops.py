# OOPS -> To map with real world senarios we started using object in code
#This is called Object Oriented Programming

#Class is a blueprint for creating objects.
 
#creating class
# class Student:
#     name = "Dhruv"

#creating object(instance)
# s1 = Student()
# print(s1)



"""
1.  Imperative approach 
2. Functional approach
"""
#3. Object Oriented approach (classes , objects)
"""
class ->  
object -> 

Encapsulation
Inheritence
polymorphism
Data abstraction


"""
# class Animal:
#     a = "Lion"  #Attribute

#     def hello(self):  #Method
#         print("this is hello function")

# obj = Animal()
# obj1 = Animal()

# obj1.hello()
# print(obj.a)

# class Vehicle:
#     def car():
#         print("This is a function which is inside of vehicle class")

# obj = Vehicle()
# obj.car()

# class Vehicle:
#     def show(self):
#         print("This is show method")


#     def __init__(self):   #Dunder Methods
#         print("Hello , How are you")

# obj = Vehicle() #class initialize (crearting object of the class)
# obj.show()


# class Vehicle:
#     def __init__(self, color, price, fuel_type):
#         self.color = color
#         self.price = price
#         self.fuel_type = fuel_type
#         print(self.color, self.price, self.fuel_type)
# obj = Vehicle("Red", "10Lakh", "CNG")

"""
CONSTRUCTOR -> jaise hi class ka object bnega constructor run hoga,
               and it will ask for some inputs if not given the code will not work
"""
# class Vehicle:
#     name = "Dhruv"  #class attribute
#     def __init__(self, name ,color):
#         self.name = name #instance attribute (object , self, instance)
#         self.color = color
    
#     def greet(self):
#         print("this is greet method")
#     @staticmethod #neeche vale function ko object ki koi jarurat nhi hai run hone k liye ....
    
#     def show():
#         print("this is show method")

# car1 = Vehicle("BMW" , "Black")
# car1.show()

#classmethd -> for globally change in every object.
# class Student:
#     age = 21

#     @classmethod    #jo sirf class ke andar kaam krega
#     def show(cls):
#         print(cls.age)
# obj = Student
# obj.show()

