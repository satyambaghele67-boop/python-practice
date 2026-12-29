# abstraction
# unneccessary implemention hide karke
# only jarurui info ko user ko dikhata hai 
# abstraction

# mtlb : implemention ko hide karna

# python me  abstraction 
# python me abstraction ko impliment karn eke liuye kuch chije use karte hai
# ABC our abstractmethod

# from abc import ABC , abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")


# class Cat(Animal):
#     def sound(self):
#         print("Cat meow")
    
# dog = Dog()
# dog.sound()

# cat = Cat()
# cat.sound()

























# opreter overloading
# ka matlab hai ki execting opreter (+,-,*,/) ko aapni classes ke objects  ke liye custam behavier dena 

# dunder method
# jinke starting me our, end me double under(__) score hota haii use dunder method kahte hai 
# __init__()
# __str__()
# __len__()
# __eq__()
# __add__()

# class Student:
#     def __init__(self,marks):
#         self.marks = marks

#     def __add__(self,other):
#         return self.marks + other.marks



# class Student:
#     def show(self):
#         print("hello student")

# s1 = Student()
# s1.show()



class Student:
    def __init__(self):
        print("hello student")

s1 = Student()
