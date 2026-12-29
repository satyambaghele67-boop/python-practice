# class BankAccount:

#     def __init__(self,name,balance):
#         self.name = name
#         self.balance = balance

#     def deposit(self,amount):
#         if amount > 0:
#              self.balance = self.balance+amount
#              print("Amount deposit successfully!")
#         else:
#             print("invalid deposit  amount")


#     def withdraw(self,amount):
#         if amount <= 0:
#             print("invalid withdraw amount")
#         elif amount > self.balance:
#             print("insufficiant balance")
#         else:
#             self.balance = self.balance-amount
#             print("withdraw successfully!")

#     def check_balance(self):
#         print("acount holder name",self.name)
#         print("current balance",self.balance)

# acount1 = BankAccount("rahul",5000)
# acount1.check_balance()


#multilevel enheritance

#ek class dusri class ko inharute  karti hai our lphir teesri class us dusri claass ko inharit karti hai 


# class GrandFather:
#     def grandfather_property(self):
#         print("Grand father has house")

# class Father(GrandFather):
#     def father_property(self):
#         print("father has car")

# class Son(Father):
#     def son_property(self):
#         print("son has a bike")


# s1 = Son()
# f1 = Father()

# s1.grandfather_property()
# f1.father_property()


#multilevel inheritance with constructor

# class Person:

#     def __init__(self,name):
#         self.name = name

# class Employee(Person):
#     def __init__(self,name,salary):
#         super().__init__(name)
#         self.salary = salary

# class Mnager(Employee):

#     def __init__(self,name,salary,department):
#         Employee.__init__(self,name, salary)
#         self.department = department

#     def display(self):

#         print("name",self.name)
#         print("salary",self.salary)
#         print("department",self.department)

# manager1 = Mnager("rahul",8787586,"it")
# manager1.display()























