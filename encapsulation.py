# encapsulation : class ke data ko directlly eccses karne ya modify karne se control karna encapsulation hai 

# access modifiers in Python 

# public - name - sab jagah access kiya ja sakta hai 
# protected - _name - intenal class me our subclass me use convantion 
# private - __name - ye sirf usi class me access hota hai 


# public
# class Student:
#     def __init__(self, name):
#         self.name = name 

# s1 = Student("rahul")
# print(s1.name)


# protected

# class Student:
#     def __init__(self):
#         self._name = "rahul"

# s1 = Student()
# print(s1._name)

# note
# accessible hota hai nut agar _name hai
# to class ke andar access nhi karna mchahiye 


#private

# class Student:
#     def __init__(self):

#         self.__marks = 85

#     def show_marks(self):
#         print(self.__marks)


# s1 = Student()
# s1.show_marks()
# print(s1.__marks)


# class BankAccount:
#     def __init__(self,balance):
#         self.__balance = balance

#     def deposit(self,amount):
#         if amount > 0:
#             self.__balance += amount
#             print("diposit successfull!")
#             print(self.__balance)
#         else:
#             print("invalid amount")

#     def withdraw(self,amount):
#         if amount <= 0:
#             print("invalid amount")

#         elif amount <= self.__balance:
#             self.__balance -= amount
#             print("withdraw successfull!")
#             print("avaliable balance", self.__balance)

#         else:
#             print("paisa nhi hai ")



# ac1 = BankAccount(1000)
# # print(ac1.deposit)


# getter asd setter method
# private methode ko update our access karne ke liye 
# geeter and setter method use hoti hsi 


# class Student:
#     def __init__(self,marks):
#         self.__marks = marks

#     def get_marks(self):
#         return self.__marks

#     def set_marks(self,marks):
#         if 0 <= marks <= 100:
#             self__marks = marks 
#         else:
#             print("invalid marks")


# s1 = Student(88)

# s1.set_marks(89)
# print(s1.get_marks())





