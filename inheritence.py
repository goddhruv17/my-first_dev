"""
INHERITENCE:
jab ek class dusri class ke sare attributes aur methods ko access kar paye 
1. Single level -> Ek parent class aur ek Child class
2. Multilevel ->  do parent do child class(chain of class)
3. Hierachial -> single paraent multiple child
4. Multiple -> do parent ek child
5. Hybrid -> combination of two type of inheritence

Child class / Derived class -> jo properties (attributes /method)
"""
# class Vehicle:  #Parent class / Base class
#     def __init__(self, name):
#         self.name = name
        
    
#     def show(self):
#         print(f"This is Vehicle class show method, Vehicle is {self.name}")

# class ElectricCar(Vehicle):    #Child Class / Derived Class
#     def __init__(self, name, battery):
#         super().__init__(name)   
#         self.battery = battery

#     def hello(self):
#         print("This is ElectricCar class..... {self.name}, {self.battery}")
# obj = ElectricCar("BMW", 1200)
# obj.hello()


# class Vehicle: 
#     def __init__(self,name):
#         self.name = name

#     def show(self):
#         print("This is Vehicle class")

# class ElectricCar(Vehicle):
#     def __init__(self,name,battery):
#         super().__init__(name)
#         self.battery = battery

#     def display(self):
#         print("This is ElectricCar Class")

# class PetrolCar(ElectricCar):
#     def __init__(self, name,battery,mileage):
#         super().__init__(name,battery)
#         self.mileage = mileage
#     def show2(self):
#         print(self.name, self.battery, self.mileage)
    
# obj = PetrolCar("BMW", 2300 , 12)
# obj.show2()



# class Vehicle:     # Parent Class
#     name = "Vehicle"

#     def show(self):
#         print("This is Vehicle class")

# class ElectricCar(Vehicle):   #Child class1
#     def display(self):
#         print("This is ElectricCar class")

# class PetrolCar(Vehicle):     # Child Class 2
#     def greet(self):
#         print("Hello this is PetrolCar class")

# obj = PetrolCar()
# obj.show()
# print(obj.name)


# class Vehicle:
#     def __init__(self, model, brand):
#         self.model = model
#         self.brand = brand

#     def start(self):
#         print(f"{self.model}, {self.brand} starting...")

# class ElectricCar(Vehicle):
#     def __init__(self,model, brand, battery):
#         super().__init__(model, brand)
#         self.battery = battery
#     def show(self):
#         print(f"{self.model}, {self.brand}, {self.battery} staring...")

# class PetrolCar(Vehicle):
#     def __init__(self, model, brand, ltr):
#         super().__init__(model, brand)
#         self.ltr = ltr

#     def run(self):
#         super().start()   #Vehicle class ka function phle run hoga
#         print(f"{self.model}, {self.brand}, {self.ltr} staring...")

# obj = PetrolCar("M5", "BMW", 14)
# obj.run()

#Multiple class
# class ElectricCar:
#     def show(self):
#         print("This is ElectricCar class")

# class PetrolCar:
#     def show2(self):
#         print("This is PetrolCar class")

# class HybridCar(ElectricCar,PetrolCar):
#     pass
# obj = HybridCar()
# obj.show()
# obj.show2()
"""
Hybrid Inheritence
"""
# class A:
#     def show_a(self):
#         print("This is A class")
# class B(A):
#     def show_b(self):
#         print("This is B class ")
# class C(A):   #Hierarchial Inheritence
#     def show_c(self):
#         print("This is C class")
# class D(B, C): #Multiple Inheritence
#     pass

"""
POLYMORPHISM - Method Overridding
"""
# class A:
#     def show(self):
#         print("This is parent class A")
# class B(A):
#     def show(self):
#         print("This is Child class B")

# obj = B()
# obj.show()

# class Student:
#     def __init__(self):
#         self.name = "Dhruv"  #Public Attribute
#         self._age = 24       #Protected Attribute
#         self.__marks = 70    #Private Attribute (Kabhi bhi class ke bahar direct access nhi ho skta)
    
    
#     def get_marks(self):         #Getter Method
#         print(self.__marks)
    
#     def set_marks(self,marks):    #Setter Method
#         self.__marks = marks
    
#     def __secret(self):           #Private Method
#         print("This is private method")

#     def show(self):
#         self.__secret()

# obj = Student()
# obj.set_marks(55)
# print(obj.name)
# print(obj._age)
# obj.get_marks()
# obj.show()

# from abc import ABC , abstractmethod
# class Parent(ABC):  #Abstract Class/ Template Class

#     @abstractmethod
#     def show(self):
#         pass

#     def display(self):
#         print("This is display function....")

# class Child(Parent):
#     def show(self):
#         print("This is Child class")

# obj = Child()
# obj.show()
# obj.display()

# from abc import ABC, abstractmethod
# class Payment(ABC):
#     @abstractmethod
#     def pay(self, amount):
#         pass

#     def show(self):
#         print("This is Parent Class ")
# class UPI(Payment):
#     def pay(self, amount):
#         self.amount = amount  #Instance Attribute
#         print(f"Amount is {self.amount}")
# class Card(Payment):
#     def pay(self,amount) :
#         self.amount = amount  #Instance Attribute
#         print(f"Amount is {self.amount}")   

    
#     def details(self):
#         print("this is Card class ")

# obj = Card()
# obj.pay(1000)

