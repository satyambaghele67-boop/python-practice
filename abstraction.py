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



# class Student:
#     def __init__(self):
#         print("hello student")

# s1 = Student()


# class ShopingCart:
#     def __init__(self,price):
#         self.price = price
#     def __add__(self,other):    
#         return ShopingCart(self.price + other.price)

# cart1 = ShopingCart(100)
# cart2 = ShopingCart(600)

# total = cart1+cart2
# print("total shoping amount:", total.price)



# class Book:
#     def __init__(self,price):
#         self.price = price

#     def __add__(self,other):
#         return Book(self.price + other.price)

# book1 = Book(890)
# book2 = Book(987)

# total = book1 + book2

# print("total book price :", total.price)



# __str__()

# kisi object ko redeable string me represent krne ke liye 
# 


# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def __str__(self):
#         return f"name: {self.name}, marks: {self.marks}"
# s1 = Student("rahul", 85)
# print(s1)



# __repr__() method
# kisi bhi object ka developer freindly represtetion return karta hai 

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def __repr__(self):
#         return f"Student{self.name}, {self.marks}"

# s1 = Student("  rahul",75)
# print(repr(s1))


# __len__() method
# lisi bhi object ki lenth ya phir tottal count return karne ke liye hota  hai 


# nums = [10,20,30,40]
# print(len(nums))

# class ShoppingCart:
#     def __init__(self,products):
#         self.products = products

#     def __len__(self):
#         return len(self.products)


# cart = ShoppingCart(["laptop", "mobile" , "mouse" , "keyboard"])
# print(len(cart))


