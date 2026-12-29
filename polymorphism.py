#defination 
# poly+morphism

#  poly = many(bahut sare)
# morphism = form (roop)

# many form 
# kisi method ke many forms

# python me polymorphism ka matlab hai same method 
# namem, different different classes ke,liye 
# different behave kar sakta  hai 




#exm. 

# class Dog:
#     def sound(self):
#         print("Dog bhokta hai ")

# class Cat:
#     def sound(self):
#         print("cat meows")

# dog1 = Dog()
# cat1 = Cat()

# dog1.sound()
# cat1.sound()

#polymorphism with inheritance
#(methord overrriding)
# jab child class perent class ke  exixting methord ko aapne according redifine karti hai to use 
#methord overriding kahte hai


# class Animal:
#     def sound(self):
#         print("animal makes sound")

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")

# class Cat(Animal):
#     def sound(self):
#         print("Cat meows")

# animal =  Animal()
# dog = Dog()
# cat = Cat()


# animal.sound()
# cat.sound()
# dog.sound()

# polymorphism with functions   
# 

# class Dog:

#     def sound(self):
#         print("bark")

# class Cat:
#     def sound(self):
#         print("meow")

# def make_sound(animal):
#     animal.sound()


# dog1 = Dog()
# cat1 =Cat()

# make_sound((dog1))
# make_sound((cat1))



# polymorphism with built in function 

# print(len("python"))

# print(len([10,20,30,]))

# print(len((1,2,3)))


# methord overloading 
# same class me , same method name ke multiple method 
#lekin unke parameters different hona 
#method overloading kahlata hai 



# java - style overloading

# class Calculator:
#     def add(self,a,b):
#         print(a)

#         def add(self,a,b):
#             print(a+b)


# obj = Calculator()

# obj.add(10)
# obj.add(10,20)


# methord overlosading using *args

# class Calculator:
#     def add(self,*args):
#         total = 0

#         for num in args:
#             total = total + num
#         print(total)



