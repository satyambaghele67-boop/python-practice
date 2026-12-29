# import json
# import os

# filename = "student_data.json"

# def load_data():
#     if os.path.exists(filename):
#         with open(filename, "r") as file:
#             return json.load(file)
#     return{}

# def save_data(data):
#     with open(filename, "w") as file:
#         json.dump(data,file,indent=4)

# def create_profile(data):
#     print("\n---CREATE STUDENT PROFILE---")

#     name = input("Enter Name:")
#     age = input("Enter Age:" )
#     college = input("Enter collage:")
#     course = input("Enter Course:")
#     skills = input("Enter skills:")
#     email = input("Enter Email:")

#     data["name"] = name
#     data["age"] = age
#     data["collage"] = college
#     data["course"] = course
#     data["skill"] = skills.split(",")
#     data["email"] = email

#     save_data(data)
#     print("\nProfile created Successfully!")

# def show_profile(data):
#     print("\n---STUDENT PROFILE---")


#     if not data:
#         print("no profile found!")
#         return

#     for key, value in data.items():
#         print(key.capitalize(), ":", value)


# def add_project(data):
#     if not data:
#         print("Create your profile first!")
#         return


#     project = input("Enetr project name:")
#     description = input("Enter project Description:")

#     if "project" not in data:
#         data["project"] = []

#     data["projects"].append({
#         "name": project,
#         "description": description
#     })


#     save_data(data)
#     print("Project Added Successfully!")

# def show_projects(data):
#     print("\n---MY PROJECTS---")

#     projects = data.get("projects",[])

#     if not projects:
#         print("No Projects Availavle!")
#         return

#     for number,project in enumerate(projects,1):
#         print("\nProject:",number)
#         print("Name:", project["name"])
#         print("Description:",project["description"])

# def add_skill(data):
#     if not data:
#         print("Create your profile first!")
#         return

#     skill = input("Enetr New skill:")

#     if "skill" not in data:
#         data["skill"] = []

#         data["skills"].append(skill)

#         save_data(data)
#         print("skill added successfully!")


# def main():
#     data = load_data()

#     while True:
#         print("\n==============================")
#         print("     STUDENT CAREER HUB")
#         print("==============================")
#         print("1. Create Profile")
#         print("2. Show Profile")
#         print("3. Add Project")
#         print("4. Show Projects")
#         print("5. Add Skill")
#         print("6. Exit")

#         choice = input("\nEnter Your Choice: ")

#         if choice == "1":
#             create_profile(data)

#         elif choice == "2":
#             show_profile(data)

#         elif choice == "3":
#             add_project(data)

#         elif choice == "4":
#             show_projects(data)

#         elif choice == "5":
#             add_skill(data)

#         elif choice == "6":
#             print("Thank You!")
#             break
#         else:
#             print("invalid Choice!")

# main()



# products = {
#     1: {"name": "laptop", "price": 45000},
#     2: {"name": "Mouse", "price":500},
#     3: {"name": "keybord", "price": 1200},
#     4: {"name":  "headphones","price":2000},
#     5: {"name": "USB Drive", "price": 100000},
#     6: {"name": "monitor", "price" : 20000},
#     7: {"name": "Speaker", "price": 60000}
#         }

# cart = {}

# username = "admin"
# passowrd = "1234"

# print("="*40)
# print("     SMART SHOPPING SYSTEM")
# print("="*40)


# user = input("Enetr username:- ")
# pwd = input("Enter password:- ")

# if user == username and pwd == passowrd:
#     print("login successful!")

#     while True:

#         print("======MAIN MENU ======")
#         print("1. show products")
#         print("2. Add product")
#         print("3. view cart")
#         print("4. remove product")
#         print("5. general bill")
#         print("6. Exit")


#         choice = input("Enter your choice:- ")


#         if choice == "1":
#             print("Avaliable product")

#             for key, value in products.items():

#                 print(
#                     key,
#                     value["name"],
#                     "RS.",
#                     value["price"]
#                 )


#         elif choice == "2":

#             product_id = int(
#                 input("Enter product id:")
#             )

#             if product_id in products:

#                 quantity = int(
#                     input("enter quantity:")
#                 )

#                 if quantity > 0:
#                     if product_id in cart:
#                         cart[product_id]+= quantity

#                     else:
#                         cart[product_id] = quantity
#                     print("product Added successfuly")
#                 else:
#                     print("invalid quantity")

#             else:
#                 print("product not found")

#         elif choice == "3":
#             if len(cart) == 0:
#                 print("your cart is emoty")
#             else:
#                 print("your shopping cart")

#                 for key, quantity in cart.items():

#                     name = products[key]["name"]
#                     price = products[key]["price"]

#                     total = price*quantity

#                     print(name,quantity,total)

#         elif choice == "4":

#             product_id= int(
#                 input("enter your product_id:")
#             )

#             if product_id in cart:
#                 del cart[product_id]
#                 print("product rempved!")

#             else:
#                 print("product not in cart ")

#         elif choice == "5":

#             if not cart:
#                 print("cart is emoty!")
#             else:
#                 subtotal = 0

#                 print("================final bil ===============")

#                 for key, quantity in cart.items():

#                     name = products[key]["name"]
#                     price = products[key]["price"]

#                     amount = price * quantity

#                     subtotal += amount

#                     print(
#                         name,
#                         "x",
#                         quantity,
#                         "=",
#                         amount
#                     )


#                     print("-------------------------------------------------")

#                     print("subtotal",subtotal)

#                     if subtotal >= 5000:
#                         discount = subtotal*0.10
#                     else:
#                         discount = 0

#                         after_discount = subtotal-discount
#                         gst = after_discount*0.18
#                         final_amount = after_discount + gst

#                         print("FINAL AMOUNT:", final_amount)
#                         print("GST(18%):",gst)

#                         print("----------------------")

#                         print("final amount:", final_amount)
#                         print("THANK YOU FOR SHOPPING!")

#                         cart.clear()

#         elif choice == "6":

#             print("Thank you")
#             break

#         else:
#             print("invalid choice!")

# else:
#     ("Wrong username or password!")

# print("SYSTEM CLOSED")

    
# print("=====EMPOYEE SALARY SYSTEM======")
# name = input("Enter Employee Name:")
# salary = float(input("Enter basis salary:"))

# hra = salary*0.20
# da = salary*0.10
# bonus = salary*0.05

# gross_salary = salary + hra + da + bonus

# tax = gross_salary*0.05
# net_salary = gross_salary-tax

# print("=====salary slip======")
# print("Employee:", name)
# print("basic salary:", salary)
# print("HRA:", hra)
# print("DA:",da)
# print("Bonus:",bonus)
# print("Gross salary:", gross_salary)
# print("TAX:",tax)
# print("Net salary:", net_salary)


# print("salary calculate successfully")




# num = input("Enter a number:- ")

# if num == num[::-1]:
#     print("palindrome number")
# else:
#     print("Not a palindrome")


# num = int(input("Enetr Number:"))

# temp = num
# total = 0

# while temp >0:
#     digit = temp % 10
#     total += digit ** 3
#     temp //= 10

#     if total == num:
#         print("ARMSTRONG NUMBER")
#     else:
#         print("NOT a armstrong number")
        



# import json
# import os
# from datetime import datetime

# FILE = "tasks.json"


# def load_tasks():
#     if os.path.exists(FILE):
#         with open(FILE,"r")as f:
#             return json.load(f)
#         return[]

# def save_tasks():
#     with open(FILE,"w") as f:
#         json.dump(tasks,f,indent=4)

# def add_task():
#     name = input("Enter task name:")
#     priority = input("Priority (High/Medium/Low):")

#     task ={
#         "name": name,
#         "priority": priority,
#         "status": "Pending",
#         "date":
#     datetime.now().strftime("%d-%m-%y")
#     }

#     tasks.append(task)
#     save_tasks()
#     print("Task Added Successfully!")

# def show_tasks():
#     if not tasks:
#         print("No tasks available")
#         return

#     for i, task in enumerate(tasks,1):
#         print(f"\n{i}.{task['name']}")
#         print("Priority:",task["priority"])
#         print("Status:", task["status"])
#         print("Date:",task["date"])

# def complete_task():
#     show_tasks()

#     try:
#         num = int(input("\nEnter task number:"))
#         if 1 <= num <= len(tasks):
#             tasks[num-1]["status"] = "completed"
#             print("Task Completed!")
#         else:
#             print("invalid task number!")
#     except ValueError:
#         print("Enter a valid number!")

# def delete_task():
#     show_tasks()

#     try:
#         num = int(input("Enter task number to delete:"))
#         if 1 <=num <= len(tasks):
#             removed = tasks.pop(num-1)
#             save_tasks()
#             print(removed["name"],"Deleted!")
#         else:
#             print("invalid number!")
#     except ValueError:
#         print("invalid input!")

# def progress_report():
#     total=len(tasks)
#     completed = sum(
#         1 for task in tasks
#         if task["status"] == "Completed"
#     )

#     pending = total-completed

#     print("\n----------progress report-----------")
#     print("total tasks:",total)
#     print("Completed:",completed)
#     print("Pending:",pending)

#     if total > 0:
#         percentage = (completed/total)*100
#         print(f"progress:{percentage:.2f}%")

# tasks = load_tasks()
# while True:
#     print("\n=====smart task manager======")
#     print("1. add task")
#     print("2. show tasks")
#     print("3. complete task")
#     print("4. delete task")
#     print("5. progress report")
#     print("6. Exit")


#     choice = input("\nChoice option:")

#     if choice == "1":
#         add_task()

#     elif choice == "2":
#         show_tasks()

#     elif choice == "3":
#         complete_task()

#     elif choice =="4":
#         delete_task()

#     elif choice == "5":
#         progress_report()

#     elif choice == "6":
#         print("Thank you for using task maneger!")

#     else:
#         print("invalid choice! try Again.")


# import json
# import os
# from datetime import datetime

# FILE = "bank_data.json"

# def load_data():
#     if os.path.exists(FILE):
#         with open(FILE,"r")as f:
#             return json.load(f)

#         return {
#             "name": "Student",
#             "pin": "1234",
#             "balance": 5000,
#             "history":[]
#         }


# def save_data():
#     with open(FILE,"W") as f:
#         json.dump(account,f,indent=4)

# def verify_pin():
#     pin = input("Enter your pin:")
#     return pin == account["pin"]


# def transaction(message,amount):
#     account["histry"].append({
#         "message": message,
#         "amount": amount,
#         "date": datetime.now().strftime("%d-%m-%y %h:%m")
#     })


#     save_data()

# def check_balance():
#     print("\nyour balance:",account["balance"])

# def deposite():
#     try:
#         amount = float(input("Enter deposite amount:"))

#         if amount <=0:
#             print("invalid Amount!")
#             return

#         account["balance"] += amount
#         transaction("Deposit",amount)
#         print("Money Depositeed successfully!")

#     except ValueError:
#         print("invalid input!")

# def show_histry():
#     print("\n-------transaction histry----------")

#     if not account["histry"]:
#         print("No transaction found!")
#         return

#     for item in account["histry"]:
#         print("\ntype:",item["messsage"])
#         print("Amount:",item["amount"])
#         print("Date:",item["date"])

# def change_pin():
#     if verify_pin():
#         new_pin = input("Enter new 4 digit pin:")

#         if len(new_pin) == 4 and new_pin.isdigit():
#             account["pin"] = new_pin
#             save_data()
#             print("pin change successfully!")
#         else:
#             print("pin must contain 4 digits!")

# account = load_data()

# print("==========mini banking system========")

# if verify_pin():

#     while True:
#         print("\n1. check balance")
#         print("2. deposit money")
#         print("3. withdrawl money")
#         print("4. transaction histry")
#         print("5. change pin")
#         print("6. Exit")

#         choice = input("\nEnter choice:")

#         if choice == "1":
#             check_balance()

#         elif choice == "2":
#             deposite()

#         elif choice == "3":
#             "withdrawl"()

#         elif choice == "4":
#             show_histry

#         elif choice == "5":
#             change_pin()

#         elif choice == "6":
#             print("Thank you!")
#             break

#         else:
#             print("invalid choice!")

# else:

#     print("wrong pin! Access Denied.")


# import json
# import os

# FILE = "students.json"

# def load_satudents():
#     if os.path.exists(FILE):
#         with open(FILE,"r") as f:
#             return json.load(f)
#         return[]

# def save_students(students):
#     with open(FILE,"w") as f:
#         json.dump(students,f,indent=4)

# def add_student(students):
#     name = input("Enter student name:")
#     roll = input("Enter roll number:")
#     course = input("Enetr course:")

#     student ={
#         "name":name,
#         "roll":roll,
#         "course": course
#     }

#     student.append(student)
#     save_students(students)
#     print("Student added successfully")

# def show_students(students):
#     if not students:
#         print("No students found!")
#         return

#     for s in students:
#         print("------------------------")
#         print("Name:",s["name"])
#         print("Roll:",s["roll"])
#         print("course:",s["course"])

# def search_student(students):
#     roll = input("Enter roll number")

#     for s in students:
#         if s["roll"] == roll:
#             print("Student found!")
#             print(s)
#             return

#         print("students not found!")

# def delete_student(students):
#     roll = input("Enter roll number to delete:")
#     if s["roll"] == roll:
#         students.remove(s)
#         save_students(students)
#         print("Student deleted!")

# def main():
#     students = load_satudents()

#     while True:
#         print("\n=====student management=======")
#         print("1. Add Student")
#         print("2. Show students")
#         print("3. Search student")
#         print("4. Delete Student")
#         print("5. Exit")

#         choice = input("Enter your choice:__-")


#         if choice == "1":
#             add_student(students)

#         elif choice == "2":
#             show_students(students)

#         elif choice == "3":
#             search_student(students)

#         elif choice == "4":
#             delete_student(students)

#         elif choice == "5":
#             print("thank you!")
#             break

#         else:
#             print("invalid choice!")


# main()




# import json
# import os
# from datetime import datetime

# FILE = "expenses.json"

# def load_data():
#     if os.path.exists(FILE):
#         with open(FILE,"r") as f:
#             return[]

# def save_data(data):
#     with open(FILE,"w") as f:
#         json.dump(data,f,indent=4)

# def add_expense(data):
#     title = input("Expense name: ")
#     amount = float(input("Enter amount: "))
#     category = input("Category:")


#     expense = {
#         "title": title,
#         "amount": amount,
#         "category": category,
#         "date":
# datetime.now().strftime("%d-%m-%y")
#     }


#     data.append(expense)
#     save_data(data)

#     print("Expense added successfully!")


# def show_expensses(data):
#     if not data:
#         print("no Expenses found!")
#         return

#     for i, item in enumerate(data,1):
#         total = sum(item["amount"] for item in data)
#         print("total Expenses: $",total)

# def category_report(data):
#     report = []


#     for item in data:
#         category = item["category"]
#         report[category] = report.get(category,0)+item["amount"]

#         print("\n======CATEGORY REPORT=======")


#         for category,amount in report.item():
#             print(category,":",amount)


# def main():
#     data = load_data()

#     while True:
#         print("\n=====EXPENSE TRACKEKR========")
#         print("1. Add Ecpense")
#         print("2. show expenses")
#         print("3. total expense")
#         print("4. category report")
#         print("5. Exit")

#         choice = input("choose option:")


#         if choice == "1":
#             add_expense(data)

#         elif choice == "2":
#             show_expensses(data)

#         elif choice == "3":
#             total_expense(data)

#         elif choice == "4":
#             category_report(data)

#         elif choice == "5":
#             print("goodbye!")
#             break

#         else:


# num = int(input("Enter your number: "))
# num1 = int(input("Enter your second number: "))


# print(num*num1)

# num = input("Enter your number to add the number of str")
# num1 = input("Enter the max number number of the max by the diffalt odder ")


# print(num+num1)
# print(num-num1)
# print(num*num1)

# import random
# import time

# print("="*40)
# print("     number detective game")

# score = 0
# round = 5

# print("\nthik of a number between 1 and 100.")
# print("I will try to guess it !")

# time.sleep(1)

# for round_no in range(1,round+1):
#     low = 1
#     high = 100
#     attempts = 0

#     print(f"\nround {round_no}")

#     while low <= high:

#         guess = (low+high)//2
#         attempts += 1

#         print("\nmy guess is:",guess)

#         answer = input("is it (H)igher,(L)ower or (C)orrect?").lower()

#         if answer == "c":
#             print("i found your number!")
#             print("Attempts:",attempts)
#             score += 10
#             break

#         elif answer == "h":
#             low = guess +1

#         elif answer == "i":
#             high= guess -1

#         else:
#             print("invalid input!")
#             attempts

#     if low > high:
#         print("your answer were inconsistent!")


# print("\n" + "="*40)
# print("game over")
# print("your score:",score,"/",round*10)


# if score == 50:
#     print("Excellent! you are a great player")
# elif score >= 30:
#     print("good performence!")
# else:
#     print("better luck next time")


# print("40"*40)


# import os
# import shutil

# path = input("Enter folder path:")

# category = {
#     "images":[".jpg",".png",".jpeg",".gif"],
#     "Videos":[".mp4",".mkv",".avi"],
#     "Documents": [".pdf",".docx",".txt"],
#     "Mosic": [".py",".exe",".jawa"],
#     "othrs":[]
# }

# if not os.path.isdir(path):
#     print("invalid folder path!")

# else:
#     files = os.listdir(path)


#     for file in files:

#         full_path = os.psth.join(path,file)

#         if os.path.isfile(full_path):

#             extension = os.path.splittext(file)[1].lower()

#             folder = "others"

#             for category,extensions in category.items():

#                 if extension in extensions:
#                     folder = category
#                     break

#                 destination = os.pathjoin(path,folder)

#                 os.makedirs(destination,exist_ok=True)

#                 new_path = os.path.join(destination,file)

#                 if os.path.exists(new_path):
#                     print("Skipped:",file)
#                     continue

#                 shutil.move(full_path,new_path)

#                 print("moved:",file,"->",folder)


#             print("\nAll files organized successfully!")


# expenses =[]

# def add_expense():
#     name = input("Enter expense name:")
#     amount = float(input("Enter amount:"))
#     category = input("Enter category")

#     expenses.append({
#         "name":name,
#         "amount":amount,
#         "category":category
#     })

#     print("Expense added successfully!")


# def show_expenses():
#     if not expenses:
#         print("no expenses found")
#         return

#     print("\n---EXPENSE HISTORY---")

#     for i, item in enumerate(expenses,1):
#         print(f"{i}.{item['name']}-rs.{item['amount']} ({item['category']})")


# def total_expense():
#     total = sum(item["amount"] for item in expenses)
#     print("total expense:Rs.",total)


# def search_category():
#     category = input("Enter category to search:").lower()


#     for item in expenses:
#         if item ["category"].lower() == category:
#             print(item["name"],"-",item["amount"])


# while True:
#     print("\n=======EXPENSE TRACKER======")
#     print("1. add expenses")
#     print("2. show expenses")
#     print("3. total Expense")
#     print("4. search category")
#     print("5.Exit")


#     choice = input("choose option:")

#     if choice == "1":
#         add_expense()
#     elif choice == "2":
#         show_expenses()
#     elif choice == "3":
#         total_expense()
#     elif choice == "4":
#         search_category()
#     elif choice == "5":
#         print("thank you!")
#         break
#     else:
#         print("invalid choice")


# import random
# import string
# import datetime
# import math

# notes = []
# tasks = []

# def calculator():
#     try:
#         a = float(input("Enter your first number"))
#         op = input("Enter operator(+,-,*,/,**):")
#         b = float(input("Enter secound number:"))

#         if op == "+":
#             print("Answer:",a+b)
#         elif op == "-":
#             print("Answer:",a-b)
#         elif op == "*":
#             print("a*b")
#         elif op == "/":
#             print("Answer:",a/b if b!=0 else "cannot divide by zero")
#         elif op == "**":
#             print("Answer:",a**b)
#         else:
#             print("invalid operator!")

#     except ValueError:
#         print("Enter valid numbers!")


# def generate_password():
#     lenght = int(input("password lenght:"))
#     if lenght < 4:
#         print("minimum lenght is 4")
#         return

#     chars = string.ascii_letters+string.digits+"!@#$%&*"
#     password = "".join(random.choice(chars) for _ in range(lenght))
#     print("Generated password:",password)


# def add_note():
#     note = input("Write your note:")
#     notes.append(note)
#     print("note saved!")



# def show_notes():
#     for i, note in enumerate(notes,1):
#         print(i,".",note)


# def add_task():
#     task = input("Enetr your task:")
#     tasks.append({"task":task,"done":False})
#     print("task added!")


# def show_tasks():
#     for i, task in enumerate(tasks,1):
#         status = "Done" if task["Done"] else "pending"
#         print(i,task["task"],"-",status)



# def complete_task():
#     show_tasks()
#     try:
#         num = int(input("enter task number:"))
#         tasks[num-1]["done"] = True
#         print("Task completed!")
#     except (ValueError,IndexError):
#         print("invalid task number!")


# def show_time():
#     now = datetime.datetime.now()
#     print(now.strftime("%d-%m-%Y %I:%M:%s%p"))





# def main():
#     while True:
#         print("\n========SMART ASSISTANT========")
#         print("1. calculator")
#         print("2. password generator")
#         print("3. Add note")
#         print("4.show notes")
#         print("5. Add task")
#         print("6. Show task")
#         print("7. complete task")
#         print("8. date & time")
#         print("9. Exit")


#         choice = input("\nchoose option:")

#         if choice == "1":
#             calculator()
#         elif choice == "2":
#             generate_password()
#         elif choice == "3":
#             add_note()
#         elif choice == "4":
#             show_notes()
#         elif choice == "5":
#             add_task()
#         elif choice == "6":
#             show_tasks()
#         elif choice == "7":
#             complete_task()
#         elif choice == "8":
#             show_time()
#         elif choice == "9":
#             print("Assistant shutting down. Goodbye!")
#             break
#         else:
#             print("invalid choice!")



# main()




# import random
# import time

# player = {
#     "name":"",
#     "money":1000,
#     "energy":100,
#     "knowledge":0,
#     "skills":0,
#     "day":1,
#     "job":False
# }


# events = [
#     "you found a new opportunity!",
#     "A friend gave you a gift!",
#     "you received a surprise bonus!",
#     "you learned something interesting!"
#     "nothing special happend today."
# ]


# def status():
#     print("\n======PLAYER STATUS======")
#     for key, value in player.items():
#         print(f"{key.capitalize()}:{value}")


# def study():
#     if player["energy"] >= 15:
#         player["knowledge"] += 10
#         player["you studied python! +10 knowledge"]
#     else:
#         print("not enough energy!")


# def workout():
#     if player["energy"] >= 20:
#         player["skills"] += 5
#         player["energy"] -= 20
#         print("training completed! +5 skills")
#     else:
#         print("you need rest")


# def work():
#     if player["job"]:
#         if player["energy"] >= 25:
#             salary = random.randint(200,500)
#             player["momey"] += salary
#             player["energy"] -= 25
#             print("you earned", salary)
#         else:
#             print("get a job first!")


# def apply_job():
#     if player["knowledge"] >= 20:
#         player["job"] = True
#         print("Congratulations! you got a job!")
#     else:
#         print("study more to qualify!")


# def rest():
#     player["energy"] = min(100,player["energy"]+40)
#     print("Energy restored!")




# def next_day():
#     player["day"] += 1
#     print("\nNEW day started!")
#     print(random.choice(events))



# def main():
#     player["name"] = input("Enter your name:")

#     while True:
#         print(f"\n======life simulator day{player['day']}======")
#         print("1. study")
#         print("2. workout")
#         print("3. work")
#         print("4. apply for job")
#         print("5. rest")
#         print("6. status")
#         print("7. next day")
#         print("8. exit")



#         choice = input("choose")

#         if choice == "1":
#             study()
#         elif choice == "2":
#             workout()
#         elif choice == "3":
#             work()
#         elif choice == "4":
#             apply_job()
#         elif choice == "5":
#             rest()
#         elif choice == "6":
#             status()
#         elif choice == "7":
#             next_day()
#         elif choice == "8":
#             print("game over! thanks for playing.")
#             break
#         else:
#             print("invalid choice")



# main()

# import json
# import os
# import random
# import string

# FILE = "password.json"

# def load_data():
#     if os.path.exists(FILE):
#         with open(FILE,"r") as f:
#             return json.load(f)
#         return{}



# def save_data(data):
#     with open(FILE,"w") as f:
#         json.dump(data,f,indent=4)


# def generate_password():
#     chars = string.ascil_letters + string.digits+"!@#$%&*"
#     return''.join(random.choice(chars)for _ in range(14))



# def add_password(data):
#     website = input("website:")
#     username = input("username:")
#     password = generate_password()


#     data[website] = {
#         "username":username,
#         "password":password
#     }


#     save_data(data)
#     print("generate password:",password)
#     print("saved succefully!")


# def search_password(data):
#     website = input("search website:")


#     if website in data:
#         print("username:",data[website]["username"])
#         print("password:",data[website]["password"])
#     else:
#         print("website not found!")


# def show_all(data):
#     for site,details in data.items():
#         print("\nwebsite:",site)
#         print("username:",details["username"])
#         print("password:",details["password"])


# def main():
#     data = load_data()


#     while True:
#         print("\n=======SNARTPASSWORD MANAGER=======")
#         print("1. ADD password")
#         print("2. search password")
#         print("3.show all")
#         print("4. generate password")
#         print("5. Exit")


#         choice = input("Enter choice:")

#         if choice == "1":
#             add_password(data)
#         elif choice == "2":
#             search_password(data)
#         elif choice == "3":
#             show_all(data)
#         elif choice == "4":
#             print(generate_password())
#         elif choice == "5":
#             print("good bye!")
#             break

#         else:
#             print("invalid choice!")





# main()



# import time


# print("="*45)
# print("     SMART CREER FINDER")
# print("="*45)

# name = input("Enter your name:")
# print("\nwelcome",name)


# skills = {
    
# }


# import random
# import string


# def generate_password(lenght):
#     characters = (
#         string.ascii_letters
#         +string.digits
#         +string.punctuation
#     )


#     paasword = ''.join(
#         random.choice(characters)
#         for _ in range(lenght)
#     )

#     return password


# def check_strength(password):
#     score = 0

#     if len(password) >= 8:
#         score +=1
#     if any(c.isupper() for c in password):
#         score +=1
#     if any(c.islower() for c in password):
#         score +=1
#     if any(c.isdigit() for c in password):
#         score +=1
#     if any(c in string.punctuation for c in password):
#         score +=1

#     if score <= 2:
#         return "week"
#     elif score <= 4:
#         return "medium"
#     else:
#         return "strong"



# print("=====PASSWORD SECURITY TOOL ======")


# while True:
#     print("\n generate password")
#     print("1. check password")
#     print("2. Exit")


#     choice = input("Enter choice")

#     if choice == "1":
#         length = int(input("password length:"))

#         if length <8 or length > 128:
#             print("choose length between 8 and 128")
#         else:
#             password = generate_password(length)
#             print("generate:",password)
#             print("atrength:",check_strength(password))

#     elif choice == "2":
#         password = input("Enter password:")
#         print("goodbye!")
#         break

#     else:
#         print("invalid choice!")


# import turtle
# import math
# import time


# screen = turtle.Screen()
# screen.setup(900,700)
# screen.bgcolor("black")
# screen.title("Heart Arrow Animation")
# screen.tracer(0)


# heart = turtle.Turtle()
# heart.hideturtle()
# heart.speed(0)
# heart.color("#ff1744")
# heart.pensize(3)


# heart.penup()

# for i in range(360):
#     t= math.radians(i)
#     x = 16*math.sin(t)**3
#     y = (13*math.cos(t) - 5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))

#     heart.goto(x*18,y*18)
#     if i ==0:
#         heart.pendown()


# screen.update()


# for size in [1,2,3]:
#     heart.pensize(size)
#     heart.color("#ff1744")
#     heart.penup()

#     for i in range(361):
#         t = math.radians(i)
#         x = 16*math.sin(t)**3
#         y = (13*math.cos(3*t)-math.cos(4*t))
#         heart.goto(x*18,y*18)
#         if i == 0:
#             heart.pendown()
#     screen.update


# arrow = turtle.Turtle()
# arrow.hideturtle()
# arrow.speed(0)
# arrow.color("gold")
# arrow.pensize(5)


# arrow.penup()
# arrow.goto(-350,-80)
# arrow.pendown()
# arrow.goto(350,80)


# #Arrow head
# arrow.penup()
# arrow.goto(350,80)
# arrow.pendown()
# arrow.goto(310,85)
# arrow.goto(325,55)
# arrow.goto(350,80)

# # Arrow feathers
# arrow.penup()
# arrow.goto(-350,-80)
# arrow.pendown()
# arrow.goto(-350,-80)
# arrow.pendown()
# arrow.goto(-340,-40)

# #Text

# msg = turtle.Turtle()
# msg.hideturtle()
# msg.penup()
# msg.goto(0,-270)
# msg.color("white")
# msg.write("LOVE IS FOREVER",
#           align = "center",
#           font = ("Arial",25,"bold"))

# screen.update()
# turtle.done()



# from PIL import Image
# import os



# print("="*45)
# print("     ASCII PHOTO ART GENERATOR")
# print("="*45)

# photo = "myphoto.jpg"


# if not os.path.exists(photo):
#     print("photo not found!")
#     print("put myphoto.jpg in this folder.")
#     exit()

# chars = "@%#*=+-:."

# img = Image.open(photo)

# img = img.convert("L")

# width = 100
# height = int(img.height / img.width*width*0.05)

# img =img.resize((width,height))

# pixels =img.getdata()


# print("\nGeneration your ASCII portrain...\n")

# ascii_art =""

# for i, pixel in enumerate(pixels):

#     index = pixel*(len(chars)-1) // 255

#     ascii_art += chars[index]

#     if (i+1) % width == 0:
#         ascii_art += "\n"


# print("\n"+"="*45)
# print("     YOUR ASCII PORTRAIN IS READY!")
# print("="*45)

# with open("my_ascii_art.txt","w") as file:
#     file.write(ascii_art)

# print("\nSaved as my_ascii_art.txt")


# import json
# import os
# from datetime import datetime

# FILE = "finance_data.json"

# def load_data():
#     if os.path.exists(FILE):
#         with open(FILE,"r") as f:
#             return json.load(f)
#     return[]

# def save_data(data):
#     with open(FILE,"w") as f:
#         json.dump(data,f,indent=4)

# def add_transaction(data):
#     print("\n----ADD TRANSACTION-----")

#     kind = input("income or Expense:").lower()

#     if kind not in ["income","expense"]:
#         print("invalid type!")
#         return


#     title = input("Enter title:")

#     try:
#         amount = float(input("enter amount:"))
#         if amount <= 0:
#             print("Amount must be positive!")
#             return
#     except ValueError:
#         print("invalid amount!")
#         return


#     transaction = {
#         "type":kind,
#         "title":title,
#         "amount":amount,
#         "date":
#     datetime.now().strftime("%d-%m-%y")
#     }    

#     data.append(transaction)
#     save_data(data)


#     print("Transaction saved successfully!")

# def show_report(data):
#     income = sum(
#         x["amount"] for x in data
#         if x["type"] == "income"
#     )

#     expense = sum(
#         x["amount"] for x in data
#         if x["type"] == "expense"
#     )


#     print("/n======FINACE REPORT=======")
#     print("total income:",income)
#     print("Total Expense:",expense)
#     print("net balance:",income-expense)


# def show_history(data):
#     print("\n=====transaction history======")

#     if not data:
#         print("No transation found!")
#         return

#     for i, item in enumerate(data,1):
#         print(
#             i,item["data"],
#             item["type"].upper(),
#             item["title"],
#             "$",item["amount"]
#         )


# def main():
#     data = load_data()

#     while True:
#         print("""=====================================================================SMART FINANACE MANAGER==============================================
#         1. add income/expense
#         2. show finanace report
#         3. transaction histry
#         4. exit
#         """)

#         choice = input("choose option:")

#         if choice == "1":
#             add_transaction(data)
#         elif choice == "2":
#             show_report(data)
#         elif choice == "3":
#             show_history(data)
#         elif choice == "4":
#             print("thank you for using finnance manager!")
#             break
#         else:
#             print("invalid choice" )

# main()


# import turtle
# import time


# screen = turtle.Screen()
# screen.bgcolor("black")
# screen.title("Cute Animated Eyes")


# eye = turtle.Turtle()
# eye.speed(0)
# eye.hideturtle()


# def draw_eye(x,y):
#     eye.penup()
#     eye.goto(x,y)
#     eye.color("white")
#     eye.begin_fill()
#     eye.circle(40)
#     eye.end_fill()

#     eye.goto(x+15,y+15)
#     eye.color("blue")
#     eye.begin_fill()
#     eye.circle(20)
#     eye.end_fill()


#     eye.goto(x+22,y+25)
#     eye.color("black")
#     eye.begin_fill()
#     eye.circle(9)
#     eye.end_fill()


# def draw_face():
#     draw_eye(-60,0)
#     draw_eye(60,0)


#     eye.penup()
#     eye.goto(-35,-75)
#     eye.color("red")
#     eye.pansize(4)
#     eye.pendown()
#     eye.setheading(-60)
#     eye.circle(40,120)

# while True:
#     eye.clear()
#     draw_face()
#     time.sleep(0.5)

#     eye.clear()
#     eye.penup()
#     eye.goto(-60,0)
#     eye.color("white")
#     eye.pensize(5)
#     eye.pendown()
#     eye.forward(1)
#     time.sleep(0.2)














































































































































































































































# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def display_profile(self):
#         print("name:", self.name,"age:",self.age)

# p1 = Person("riya",18)
# p2 = Person("satyam",19)


# p1.display_profile()
# p2.display_profile()


# class Student:
#     def __init__(self,name,roll_no,marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.marks = marks


#     def display_details(self):
#         print("name:",self.name)
#         print("roll number:",self.roll_no)
#         print("marks:", self.marks)

#     def calculate_grade(self):
#         if self.marks >= 90:
#             return "A"

#         elif self.marks >= 75:
#             return "B"

#         elif self.marks >= 60:
#             return "C"

#         else:
#             return "D"


# s1 = Student("Asha", 101,82)
# s2 = Student("rahul", 102,95)
# s3 = Student("Riya",103,59)

# s1.display_details()
# print("Grade:", s1.calculate_grade())


# s2.display_details()
# print("Grade:", s2.calculate_grade())

# s3.display_details()
# print("Grade:",s3.calculate_grade())




# class BankAccount:
#     def __init__(self,name,balance):
#         self.name = name
#         self.balance = balance

#     def deposite(self, amount):
#         if amount > 0:
#             self.balance  += amount
#             print("Diposite", amount, "-> balance", self.balance)
#         else:
#             print("Invalid deposite amount")

#     def withdraw(self,amount):
#         if amount <= 0:
#             print("Invalid withdrawal amount")
#         elif amount <= self.balance:
#             self.balance -= amount
#             print("withdraw", amount, "-> balance", self.balance)
#         else:
#             print("withdraw", amount, "-> rejected")

#     def check_balance(self):
#         print("Current Balance:", self.balance)


# a1 = BankAccount("satyam", 999999999999999)
# a2 = BankAccount("Rahul", 20000)

# print("Account Holder:", a1.name)
# print("Start Balance:", a1.balance)

# a1.deposite(500)
# a1.withdraw(2000)
# a1.check_balance()

# print("Account Holder:", a2.name)
# a2.deposite(500)
# a2.withdraw(1000)
# a2.check_balance()



# class Employee:


#     company_name = "techno skill"

#     def __init__(self,name, emp_id, basic_salary):
#         self.name = name
#         self.emp_id = emp_id
#         self.basic_salary = basic_salary

#     def calculate_salary(self):
#         hra = self.basic_salary*0.20
#         da = self.basic_salary*0.10


#         total_salary = self.basic_salary + hra + da

#         print("Employee Name:", self.name)
#         print("Employee ID:", self.emp_id)
#         print("Company:", Employee.company_name)
#         print("Basic salary:", self.basic_salary)
#         print("HRA:",hra)
#         print("DA:",da)
#         print("total salary:", total_salary)


# e1 = Employee("satyam", 101, 10000)
# e2 = Employee("Rahul", 102, 15000)


# e1.calculate_salary()
# e2.calculate_salary()



# class Student:
#     def __init__(self,name,roll_no,acadenic_marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.academic_marks = self.academic_marks


# class Sports:
#     def __init__(self, sports_marks):
#         self.sports_marks = sports_marks

# class Result(Student, Sports):
#     def __init__(self, name, roll_no, academic_marks, sports_marks):
#         Student.__init__(self, name, roll_no, academic_marks)
#         Sports.__init__(self, sports_marks)

#     def calculate_result(self):
#         total = self.academic_marks + self.sports_marks
#         maximum = 100 + 20

#         percentage = (total / maximum) * 100

#         print("Name:", self.name)
#         print("Roll Number:", self.roll_no)
#         print("Academic Marks:", self.academic_marks, "/ 100")
#         print("Sports Marks:", self.sports_marks, " / 20")
#         print("total marks:", total, "/", maximum)
#         print("percentage:", round(percentage, 2), "%")




# r1 = Result("Satyam", 101, 80, 18)

# r1.calculate_result()





# file = open("story.txt", "w")
# file.write("cat dog cat")
# file.close()

# file = open("story.txt", "r")
# text = file.read()
# file.close()

# characters = len(text)
# words = text.split()
# word_count = len(words)
# lines = len(text.splitlines())


# word_frequency = {}

# for word in words:
#     if word in word_frequency:
#         word_frequency[word] += 1
#     else:
#         word_frequency[word] = 1

# most_repeated = max(word_frequency, key=word_frequency.get)

# print("Text:", text)
# print("Characters:", characters)
# print("words:", word_count)
# print("Lines;", lines)
# print("Most repeated:", most_repeated)


# def add_student():
#     roll = input("Enter Roll Number: ")
#     name = input("Enter name: ")
#     marks = input("Enter marks: ")

#     file = open("students.txt", "a")
#     file.write(roll + "," + name + "," + marks + "\n")
#     file.close()

#     print("record saved successfully!")



# def view_students():
#     try:
#         file = open("srudents.txt", "r")
#         records = file.readline()
#         file.close()

#         if len(records) == 0:
#             print("No record found")
#         else:
#             print("student records:")
#             for record in records:
#                 print(record.strip())
#     except FileNotFoundError:
#         print("File missing! please add a record first. ")


# def search_student():
#     roll = input("Enter roll number to search: ")

#     try:
#         file = open("students.txt", "r")
#         found = False

#         for record in file:
#             data = record.strip().split(",")

#             if data[0] == roll:
#                 print("search result:", data[1],data[2])
#                 found = True
#                 break

#         file.close()

#         if not found:
#             print("student not found")

#     except FileNotFoundError:
#         print("File missing! please add a record first.")




# while True:
#     print("----student management system-----")
#     print("1. Add student")
#     print("2. view student")
#     print("3. search student")
#     print("4. Exit")

#     choice = input("Enter your choice:")

#     if choice == "1":
#         add_student()

#     elif choice == "2":
#         view_students()

#     elif choice == "3":
#         search_student()

#     elif choice == "4":
#         print("Thank you!")
#         break

#     else:
#         print("Invalid choice!")


# class Vehicle:
#     def __init__(self, brand, speed):
#         self.brand = brand
#         self.speed = speed

#     def show_details(self):
#         print("Brand:", self.brand)
#         print("Speed:", self.speed)

# class Car(Vehicle):
#     def __init__(self, brand, speed, doors):
#         super().__init__(brand, speed)
#         self.doors = doors

#     def show_details(self):
#         super().show_details()
#         print("Doors:", self.doors)

# class Bike(Vehicle):
#     def __init__(self, brand, speed, engine_cc):
#         super().__init__(brand, speed)
#         self.engine_cc = engine_cc

#     def show_details(self):
#         super().show_details()
#         print("Engine CC:", self.engine_cc)

# class Truck(Vehicle):
#     def __init__(self, brand, speed, load_capacity):
#         super().__init__(brand, speed)
#         self.load_capacity = load_capacity

#     def show_details(self):
#         super().show_details()
#         print("Load capacity:", self.load_capacity, "Ton")


# car = Car("Nova" , 90, 4)
# bike = Bike("Honda", 100,150)
# truck = Truck("tata", 80, 10)


# car.show_details()

# bike.show_details()

# truck.show_details()

# class Libary:
#     def __init__(self):
#         self.books = []
#         self.load_books()


#     def load_books(self):
#         try:
#             with open("books.txt", "r") as file:
#                 for line in file:
#                     data = line.strip().strip("|")

#                     if len(data) == 2:
#                         self.books.append({
#                             "name": data[0],
#                             "author": data[1]
#                         })

#         except FileExistsError:
#             pass

#     def save_books(self):
#         with open("books.txt","w") as file:
#             for book in self.books:
#                 file.write(
#                     book["name"] + "|" +
#                     book["author"] + "\n"

#                 )   

#     def add_book(self):
#         name = input("Enter book name: ")
#         author = input("Enter author name:")


#         self.books.append({
#             "name": name,
#             "author": author,
#         })

#         self.save_books()
#         print("books added successfully!")

#     def display_books(self):
#         if len(self.books) == 0:
#             print("\nLibrary Books:")

#             for book in self.books:
#                 print("Book:", book["name"],
#                       "| Author:", book["author"])

#     def search_book(self):
#         name = input("Enter book name: ")


#         for book in self.books:
#             if book["name"].lower() == name.lower():
#                 print("search:", book["name"], "-> book found")
#                 print("author:", book["auhtor"])
#                 return

#         print("Book not found")


# def remove_book(self):
#     name = input("Enter book name to remove: ")

#     for book in self.books:
#         if book["name"].lower() == name.lower():
#             self.books.remove(book)
#             self.save_books()

#             print("Book no longer listed")
#             return

#     print("book not found")


# library = Libary()

# while True:

#     print("\n----LIBRARY MANAGEMENT SYSTEM ---")
#     print("1. Add book")
#     print("2. Display Books")
#     print("3. search Books")
#     print("4. remove  book")
#     print("5. Exit")

#     choice = input("Enter your choice: ")

#     if choice == "1":
#         library.add_book()

#     elif choice == "2":
#         library.display_books()

#     elif choice == "3":
#         library.search_book()

#     elif choice == "4":
#         library.remove_book()

#     elif choice == "5":
#         print("Thank oyu!")
#         break

#     else:
#         print("invalid  choice!")




# class Calculator:

#     calculator_name = "basic"

#     def addition(self, a, b):
#         return a + b

#     def subtraction(self, a, b):
#         return a-b

#     @classmethod
#     def change_name(cls, name):
#         cls.calculator_name = name


#     @staticmethod
#     def even_odd(num):
#         if num % 2 == 0:
#             return "Even"
#         else:
#             return"odd"

# c1 = Calculator()

# print("Addition:" , c1.addition(8, 3))
# print("Subtraction:", c1.subtraction(8, 3))


# Calculator.change_name("Smart")
# print("name change: basic -> ", Calculator.even_odd(7))




