#exception 
# exception ek run type error hai jo program ko excetruction ko rokta hai 




# a = int(input("Enter your number:-  "))
# b = int(input("Enetr your number:- "))

# result = a/b
# print(result)

# try and except


# 1. zero division error 
# try:
#     a = 10
#     b = 9

#     result = a/b
# except:
#     print("something went wrong ")

# print("program completed")


# 2. value error 
# jab hum kisi invalid value ko convert karne ka try karte hai 

# num = int("2")

# print(num)

# try:
#     num = int("hello")
#     print(num)
# except:
#     print("please enter a valid number")


# try:
#     a = int(input("Enetr your first number"))
#     b = int(input("Enter your second number"))

#     print(a/b)
# except:
#     print("please enter number only ")
# except:
#     print("cannot division")


#else: block

#else block tak execute hota hai jab
# try me koi exception nhi hota hai 

# try:
#     a = 10
#     b = 5
#     result = a/b
# except:
#     print("cannot dicide by zero ")
# else:
#     print("result", result)





# fimally block
# finally block hamesha execute  hoga 
# chahe error aaye ya na aaye 

# try:
#     a = 10
#     b = 8
#     result = a/b
# except:
#     print("cannot divided by zero ")
# else:
#     print("result",result)
# finally:
#     print("program execute pura ho gya ")




# try:
#     #risky code
# except
# #error handlin
# else
#     execute if no error
# finally
#     alway execute








# raise

#raise ka use karke hum manualy exception ganret kar sakte hai 


# age = 15

# if age < 18:
#     raise ValueError("you are not eligible ")
# print("you are elifiable")




# atm withdrawl 


# try:
#     balance = 5000

#     amount = int(input("Enter withdrawl amount:- "))

#     if amount > balance:
#         raise ValueError("insuffisint balance")

#     if amount <= 0:
#         raise ValueError("invalid withdrawl amount")

#     balance = balance - amount

#     print("withdrawl successfull")
#     print("bacha hua paisa :", balance)

# except ValueError as e:
#     print("error:",e)

# finally:
#     print("Thank you for using ATM")



# import json
# import os
# from datetime import datetime

# FILE = "expenses.json"

# def load_data():
#     if os.path.exists(FILE):
#         with open(FILE,"r") as f:
#             return json.load(f)
#         return[]


# def save_data(data):
#     with open(FILE,"W") as f:
#         json.dump(data,f , indent=4)

# def add_transaction(data):
#     print("income")
#     print("Expense")

#     choice = input("choose type:")

#     if choice == "1":
#         transaction_type = "income"
#     elif choice == "2":
#         transaction_type = "Expence"
#     else:
#         print("invalid choice!")
#         return

#     title = input("Enter Description:")
#     category = input("Enter Category")

#     try:
#         amount = float(input("Enter amount:"))
#         if amount <= 0:
#             print("Amount must be positive!")
#             return
#     except ValueError:
#         print("invalid Amount!")
#         return


#     transaction = {
#         "id": len(data)+1,
#         "type":transaction_type,
#         "title":title,
#         "category":category,
#         "amount":amount,
#         "date":
# datetime.now().strftime("%d-%m-%y")
#     }

#     data.append(transaction)
#     save_data(data)

#     print("Transaction Added successfully!")

# def show_transaction(data):
#     if not data:
#         print("No Transaction Found!")
#         return

#     for item in data:
#         print("---------------------")
#         print("ID:",item["type"])
#         print("Title:",item["title"])
#         print("Category:",item["category"])
#         print("Amount: Rs.",item["amount"])
#         print("Date:",item["date"])


# def calculate_balance(data):
#     income = sum(
#         x["amount"] for x in data
#         if x["type"] == "income"
#     )

#     expense = sum(
#         x["amount"] for x in data
#         if x ["type"] == "Expense"
#     )

#     balance = income - expense

#     print("total income:", income)
#     print("total expense:", expense)
#     print("current balance:", balance)


# def search_transaction(data):
#     keyword = input("Enetr category or title:").lower()

#     found = False

#     for item in data:
#         if(keyword in item["title"].lower()
#            or keyword in item["category"].lower()):
#             print(item)
#             found = True

#     if not found:
#         print("transaction not found!")

# def delete_transaction(data):
#     try:
#         transaction_id = int(input("Enter transaction ID:"))
#     except ValueError:
#         print("invalid ID!")
#         return

#     for item in data:
#         if item["id"] == transaction_id:
#             data.remove(item)
#             save_data(data)
#             print("transaction deleted!")
#             return

#     print("ID not found")

# def category_report(data):
#     report = {}

#     for item in data:
#         if item["type"] == "Expense":
#             category = item["category"]


#             report[category] = (
#                 report.get(category,0)+item["amount"]
#             )


#     print("Expence category report")

#     for category,amount in report.items():
#         print(category, ":", amount)


# def main():
#     data = load_data()


#     while True:

#         print("================================================")

#     print("personal expense tracker")

#     print("====================================================")

#     print("1. Add income/expense:")
#     print("2. view transactions")
#     print("3.calculate balance")
#     print("4.search transaction")
#     print("5. delete transaction")
#     print("6. category report")
#     print("7. Exit")


#     choice = input("Enter your choice:- ")

#     if choice == "1":
#         add_transaction(data)

#     elif choice == "2":
#         show_transaction(data)

#     elif choice == "3":
#         calculate_balance(data)

#     elif choice == "4":
#         search_transaction(data)

#     elif choice == "5":
#         delete_transaction(data)

#     elif choice == "6":
#         category_report(data)

#     elif choice == "7":
#         print("Thank you!")
        

#     else:
#         print("invalid choice!")

#     if__name__ == "__main__":
#     main()

# import random
# import string

# length = int(input("password length: "))

# charactrs = string.ascii_letters + string.digits + "!@#$%"

# password = ""

# for i in range(length):
#     password += random.choice(charactrs)

# print("Genereted password:", password)


# sentense = input("Enter sentence:")

# words = sentense.split()

# print("Total words:",len(words))
# print("Total characters:",len(sentense))

# vowels = 0

# for ch in sentense.lower():
#     if ch in "aeiou":
#         vowels += 1


# print("Total Vowels:",vowels)


# import random

# number = random.randint(1,100)
# attempts = 0

# print("guess the nuber")

# while True:
#     guess = int(input("Enter number:"))
#     attempts +=1

#     if guess == number:
#         print("congratulation! you won")
#         print("Attempts:",attempts)
#         break

#     elif guess <number:
#         print("too low! try again")

#     else:
#         print("too high try again")



# import json
# import os
# import random
# import string
# from datetime import datetime,date

# FILE = "nexus_data.json"


# def load_data():
#     if os.path.exists(FILE):
#         with open(FILE,"r") as f:
#             return json.losd(f)

#         return{
#             "tasks":[],
#             "expenses":[],
#             "study":[],
#             "habits":[],
#             "notes":[],
#             "goals":[],
#         }

# def save_data():
#     with open(FILE,"w") as f:
#         json.dump(data,f,indent=4)

#     data = load_data()


#     def dashboard():
#         print("\n" + "="*45)
#         print("     nexus command center")
#         print("="*45)
#         print("date:",date.today())
#         print("tasks:",len(data["tasks"]))
#         print("Expenses:",len(data["expenses"]))
#         print("study sessions:",len(data["study"]))
#         print("habits:",len(data["habits"]))
#         print("goals:",len(data["goals"]))

#     def add_task():
#         task = input("Enter task:")

#         data["tasks"].append({
#             "task":task,
#             "status":"pending",
#             "date":str(date.today())
#         })

#         save_data()
#         print("task added successfully!")

#     def show_tasks():
#         print("your tsks")

#         if not data["tasks"]:
#             print("no tasks found")
#             return

#         for i, task in enumerate(data["tasks"],1):
#             print(i,task["task"],"-",task["status"])

#     def complete_task():
#         show_tasks()

#         try:
#             n = 

