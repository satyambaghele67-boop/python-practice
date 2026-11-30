# name = input("enter your name:")
# password = int(input("enter your password"))
# if (name == "satyam" and password == 123456):
#     print("login successful")
# else:
#     print("invalid username and password")


#2nd code 
# name = input("Enter your name: ")
# number = int(input("enter your phone number: "))
# if (name == "satyam" and number == 7909453058):
#     print("its satyams phone number ")
# else:
#     print ("its unknown phone number ")

# strings 

# str1 = "This is a string. \n we are creating it in python."
# print (str1)      

# str1 = "satyam"
# str2 = "baghele"
# final_str = str1 + str2 
# print(final_str)

# creat a website 



# import random 

# num = random.randint(1,100)
# print("guess the number!")


# while True:
#     guess = int(input("enter number :"))


#     if guess == num:
#         print("YOU WON!")
#         break
#     elif guess < num:
#         print("TOO SMALL!")
#     else:
#         print("TOO BIG !")

# game code

# import random
# import time


# print("="*45)
# print("    WELCOME TO NUMBER MASTER PRO")
# print("="*45)

# name = input("enter your name:")


# score = 0
# games_played = 0

# while True:

#     print("\nChoose Your Level:")
#     print("1.Easy")
#     print("2.Medium")
#     print("3.Hard")
#     print("4.Ext")


#     choice = input("\nEnter your choice:")

#     if choice == "4":
#         print("\nThanks for playing!")
#         break

#     if choice == "1":
#         secret = random.randint(1,20)
#         chances = 7
#         level = "Easy"


#     elif choice == "2":
#         secret = random.randint(1,50)
#         chances = 6 
#         level = "Medium"


#     elif choice == "3":
#         secret=random.randint(1,100)
#         chances = 5 
#         level = "Hard"

#     else:
#         print("invalid choice! Try again.")
#         continue


#     print("\nHello",name)
#     print("Level:",level)
#     print("Guess the secret number!")


#     won = False
#     attempts = 0


#     while chances >0:
#         try:
#             guess = int(input("\nEnter your guess:"))
#         except ValueError:
#             print("Please enter a valid number!")
#             continue

#         attempts +=1 

#         if guess == secret:
#             print("\nCORRECT ANSWER!")
#             print("Congratulations",name)
#             won = True

#             points = chances*10
#             score += points

#             print("You earned", points, "points!")
#             break

#         elif guess < secret:
#             print("Too low! try a bigger number:")

#         else:
#             print("Too high! try a smaller number.")

#         chances -= 1

#         print("Chances left:",chances)

#         if chances >0:
#             if secret % 2 == 0:
#                 print("Hint: The number is even.")
#             else:
#                 print("Hint: The number is odd.")

#         if not won:
#             print("\nGAME OVER!")
#             print("Correct number was:",secret)


#             games_played +=1


#             print("\n" + "=" *35)
#             print("    GAME SUMMARY")
#             print("="*35)


#             print("Player:", name)
#             print("Level:",level)
#             print("Attempts:",attempts)
#             print("Total Score:",score)
#             print("Games playrd:",games_played)

#             print("\nDo you want to play again?")
#             again = input("Enter yes or no:").lower()

#             if again != "yes":
#                 print("\nFinal Score:", score)
#                 print("Goodbyr",name)
#                 break


#             print("\nTHANK YOU FOR PLAYING!")



# import random 
# import time
# import os


# score = 0
# speed = 0.3
# player = 2
# road_width = 5
# car = "🚗"

# print("="*35)
# print("    CAR RACING GAME")
# print("="*35)


# name = input("Enter your name:")


# print("\nWelcome",name)
# print("Avoid the enemy cars!")
# input("Press ENTER to start.....")


# while True:
#     os.system("cls" if os.name == "nt" else "clear")

# enemy = random.randint(0,road_width - 1)
# print("PLAYER:",name)
# print("SCORE:",score)
# print("SPEED:",round(1/speed,1))
# print("="*25)


# for row in range(10):
#     if row == 8:
#         line = [" "]*road_width
#         line[player] = "A"
#     elif row == 2:
#         line = [" "]*road_width
#         line[enemy] = "x"
#     else:
#         line = [" "]*road_width

#     print("|"+ " ".join(line)+"|")

# print("="*25)

# if enemy == player:
#     print("GAME OVER!")
#     print("Final Score:",score)
#     "break"

#     move = input("Move(a=left,d=right,s=stay):").lower()

#     if move =="a" and player >0:
#         enter -= 1

#     elif move == "d" and player < road_width - 1:
#         player += 1

#     elif move == "s":
#         pass

#     elif move =="q":
#         print("You quit the game!")
#         "break"

#     else:
#         print("imvalid move!")
#         "continue"


#     score += 10


#     if score % 100 == 0:
#         speed = max(0.05,speed - 0.02)

#     time.sleep(speed)

#     print("\nTHANKS FOR PLAYING!")



# import random
# import time

# player = 100
# zombies = 0
# coins = 0 
# level = 1
# ammo = 10


# print("="*40)
# print("    ZOMBIE SURVIVAL GAME")
# print("="*40)

# name = input("Enter player name:")

# print("\nWelcome",name)
# print("Survive the zombie attack!")
# input("Press ENTER to start....")


# while player > 0:


#     print("\n"+"="*35)
#     print("PLAYER:",name)
#     print("HEALTH:",player)
#     print("LEVEL:",level)
#     print("COINS:",coins)
#     print("AMMO:",ammo)
#     print("="*35)

#     print("\n1. Attack Zombie")
#     print("2. Find Coins")
#     print("3. Buy Health")
#     print("4.Reload Gun")
#     print("5. Run Away")
#     print("6. Exit Game")

#     choice = input("\nChoose action:")

#     if choice == "1":
#         if ammo >0:
#             damage = random.randint(20,40)
#             ammo -= 1
#             print("You attacked the zombie!")
#             print("Damage:",damage)
#             zombies += 1
#             coins += random.randint(5,15)
#         else:
#             print("Out of bullets! Reload first.")

#     elif choice == "2":
#         found = random.randint(1,30)
#         coins += found 
#         print("You found", found, "coins!")


#     elif choice == "3":
#         if coins >= 20:
#             coins -= 20
#             player = min(100,player +30)
#             print("Health restored!")
#         else:
#             print("not enough coins!")

#     elif choice == "4":
#         ammo += 10
#         print("Gun reloaded!")
#         print("Bullets:",ammo)

#     elif choice == "5":
#         print("You escaped from zombies!")
#         player -= random.randint(5,15)

#     elif choice == "6":
#         print("You left the game!")
#         break

#     else:
#         print("invalid choice!")
#         continue
#     if random.randint(1,100) <=60:
#         attack -= attack
#         print("\nZombie aatacked you!")
#         print("You lost",attack,"health!")

#     if zombies >= level*3:
#         level += 1
#         print("\nLEVEL UP!")
#         print("WELCOM TO LEVEL",level)


#     if player <= 0:
#         print("\nYOU ARE DEAD!")
#         print("GAME OVER!")
#         break

#     time.sleep(0.5)


#     print("\n========== FINAL RESULT==========")
#     print("pLAYER:",name)
#     print("Zombies defeated:",zombies)
#     print("Coins collected:",coins)
#     print("Level reached:",level)
#     print("Thanks for playting!")













# from turtle import *

# speed(13)
# bgcolor("#990000")
# pensize(10)
# penup()
# goto(0,50)
# pendown()
# circle(-120)
# penup()
# circle(-120,-60)
# pendown()
# pensize(5)
# right(50)
# circle(70,55)
# right(85)
# circle(75,58)
# right(90)
# circle(70,55)
# right(90)
# circle(70,58)

# penup()
# pensize(10)
# goto(80,15)
# pendown()
# seth(92)
# fd(135)
# seth(125)
# circle(30,135)
# seth(190)
# fd(50)
# seth(125)
# circle(30,135)
# seth(275)
# fd(90)
# penup()
# pensize(10)
# goto(92,-150)
# seth(240)
# pendown()
# fd(80)
# left(10)
# circle(-28,185)


# penup()
# goto(0,50)
# seth(0)
# pensize(10)
# circle(-120,-60)
# seth(200)
# pendown()
# fd(72)
# left(20)
# circle(30,150)
# left(20)
# fd(20)
# right(15)
# fd(10)
# pensize(5)
# fillcolor("#3366cc")
# begin_fill()
# seth(92)
# circle(-120,31)
# seth(200)
# fd(45)
# left(90)
# fd(52)
# end_fill()
# fd(-12)
# right(90)
# fd(40)
# penup()
# right(90)
# fd(18)
# pendown()
# right(86)
# fd(40)
# penup()
# goto(-152,-86)
# pendown()
# left(40)
# circle(35,90)

# penup()
# goto(-80,116)
# seth(10)
# pensize(5)
# begin_fill()
# fillcolor("#3366cc")
# fd(135)
# seth(-88)
# fd(37)
# seth(195)
# fd(156)
# end_fill()
# penup()
# goto(-75,38)
# seth(15)
# pendown()
# begin_fill()
# fd(158)





# str = "mera ghar"
# print(str[0:5]) 

# 1. count digits 
# 2. sum of digits 
# 3. product of digits 
# 4. revers number 
# 5. 

# palindrome number 

# num = 121
# original = num

# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10+ digit
#     num = num // 10

# if original == reverse:
#     print("Palindrome Number")
# else:
#     print("Not A Palimdrome")

# import random
# print("NUMBER GUESSING GAME")

# number = random.randint(1,100)
# attempts = 0

# while True:
#     guess = int(input("Enter your guess:"))
#     attempts += 1 
#     if guess < number:
#         print("Too low! Try again.")
#     elif guess > number:
#         print("Too high! try again.")
#     else:
#         print("Congratulations! You won!")
#         print("Attempts:", attempts)
#         break

# patients = []

# while True:
#     print("\n===== HOSPITAL MANAGEMENT=====")
#     print("1. Add patient")
#     print("2. View patients")
#     print("3. Search patient")
#     print("4. Exit")

#     choice = input("Enter choice:")

#     if choice == "1":
#         name = input("Patient name:")
#         age = input("Patient age")
#         disease = input("Disease:")

#         patients.append({
#             "name":name,
#             "age":age,
#             "disease":disease
#         })

#         print("Patient Added Successfully!")

#     elif choice == "2":
#         for p in patients:
#             print(p)

#     elif choice == "3":
#         search = input("Enter patient Name:")
#         found = False

#         for p in patients:
#             if p["name"].lower() == search.lower():
#                 print(p)
#                 found = True

#             if not found:
#                 print("Patient Not Found!")


#             elif choice == "4":
#                 print("Thank You!")
#                 break

#             else:
#                 print("invalid Choice!")

n = int(input("Enter number:"))
rev = 0

# while n > 0:
#     digit = n %10
#     rev = rev*10+digit
#     n = n // 10

#     print("Reverse:",rev)


# a = int(input("Enter a:"))
# b = int(input("Enter b:"))
# c = int(input("Enter c:"))

# small = min(a,b,c)
# print("Smallest:",small)


# a = int(input("Enter first number:"))
# b = int(input("Enter second number"))


# while b != 0:
#     a,b = b, a%b

# print("GCD:",a)

# a = int(input("Enter first number:"))
# b = int(input("Enter second number:"))

# x = a
# y = b

# while y !=0:
#     x,y = y,x % y

# lcm = (a*b) // x
# print("LCM:",lcm)

# n = int(input("Enter number:"))
# total = 0

# while n > 0:
#     total += n % 10
#     n //= 10
# print("Sum:",total)


# n = int(input("Enternumber"))
# temp = n 
# rev = 0

# while n >0:
#     rev = rev*10 +n % 10
#     n //=10

# print("Palindrome" if temp == rev else "Not palindrome")


# import random 

# number = random.randint(1,100)
# attempts = 0
# print("Welcome to the number guessing game!")
# print("guess the number between 1 and 100!")

# while True:
#     guess = int(input("guess your numbner:"))
#     attempts +=1 

#     if guess < number:
#         print("Two Low! try again")

#     elif guess > number:
#         print("Two high! try again")

#     else:
#         print("congratulations! you won!")
#         print("total attempts:",attempts)
#         break


# books = []

# while True:
#     print("\n===== LIBRERY MANEGMENT=====")
#     print("1. Add book")
#     print("2. view book")
#     print("3. Search book")
#     print("4. delete book ")
#     print("5. Exit")

#     choice = input("Enter your choice:")

#     if choice == "1":
#         book = input("enterbook name")
#         books.append(book)
#         print("book added succefully!")

#     elif choice == "2":
#         for book in books:
#             print("_",book)

#     elif choice == "3":
#         name = input("Enter book name")
#         if name is books:
#             print("book found!")
#         else:
#             print("book not found!")

#     elif choice == "4":
#         name = input("enter book name!")
#         if name is books:
#             books.remove(name)
#             print("book delete")
#         else:
#             print("book not found")

#     elif choice == "5":
#         print("thank you ")
#         break
#     else:
#         print("invalid choice ")
        

    
# import json
# import os
# import datetime import datetime

# FILE_NAME = "hospita_data.json"
# patients = []
# doctors = [
#     {"id": 101, "name": "Dr.sharma", "specialization": "cardiologist"},
#     {"id": 102, "name": "Dr.verma", "specialization": "Neurologist"},
#     {"id": 103, "name": "Dr.gupta", "specialization": "Dentist"},
#     {"id": 104, "name": "Dr.baghele", "specialization": "General Physician"}
# ]

# appointment = []
# bills = []
# medicins = []
# revenue = []

# def load_data():
#     global patients, appointment, bills, medicins, revenue

#     if os.path.exists(FILE_NAME):
#         try:
#             with open(FILE_NAME, "r") as file:
#                 data = json.load(file)

#             patients = data.get("patients",[])
#             appointment = data.get("appointment",[])
#             bills = data.get("bills",[])
#             medicins = data.get("medicins",[])
#             revenue = data.get("revenue",0)

#         except (json.JSONDecodeError, OSError):
#             print("unable to load saved data.")


# def save_data():
#     data = {
#         "patients": patients,
#         "appointment": appointment,
#         "bills": bills,
#         "medicins": medicins,
#         "revenue": revenue,
#     }

#     with open(FILE_NAME, "w") as file:
#         json.dump(data, file, indent=4)


# def line ():
#     print("=" * 65)


# def heading(title):
#     line()
#     print(title.center(65))
#     line()


# def register_patient():
#     heading("PATIENT REGISTRATION")

#     name = input("enter patient name: ")
#     age = input("enter patient age:")
#     gender = input("enter gender:")
#     phone = input("enter phone number:")
#     adress = input("enter your adress")
#     adress = input("enter your adress")

#     if not name.strip() or not age.isdigit():
#         print("Invalid patient details.")
#         return

#     patient_id = len(patients) + 1001

#     patient = {
#         "id": patient_id,
#         "name": name,
#         "age": int(age),
#         "gender": gender,
#         "phone": phone, 
#         "adress": adress,
#         "adress": adress,
#         "date": str(datetime.now())
#     }

#     patient.append(patients)
#     save_data()
#     print("Patient registered successfully!")
#     print("Patient ID:", patient_id)

# def view_patients():
#     heading("ALL REGISTERED PATIENTS")

#     if not patients:
#         print("no patients found")
#         return 
    

# accounts = {}
# def create_account():
#     name = input("Enter account holder name:")
#     account_no = input("Enter account number:")
#     balance = float(input("Enter opening balance:"))


#     accounts[account_no] = {
#         "name": name,
#         "balance": balance
#     }

#     print("Account created successfully!")

# def deposit_money():
#     account_no = input("Enter account number:")

# if account_no in accounts:
#     amount = float(input("Enter deposit amount:"))

#     if amount > 0:
#         accounts[account_no]["balance"] += amount
#         print("Money deposited successfully!")
#     else:
#         print("Invalid amount!")

# else:
#     print("Account not found!")


# def withdraw_money():
#     account_no = input("Enter account number:")



# import json
# import os
# from datetime import datetime
# FILE = "bank_data.json"

# def load_data():
#     if os.path.exists(FILE):
#         with open(FILE,"r") as f:
#             return json.load(f)
#         return {}

# def save_data(data):
#     with open(FILE,"w") as f:
#         json.dump(data, f, indent=4)

# def create_account(data):
#     name = input("Enter your name: ")
#     pin = input("Create 4 digit PIN: ")
#     account = input("Enter account number: ")

# if "account" in "data":
#     print("Account already exists!")
#     "return"

# "data"["account"] = {
#     "name: name,"
#     "pin": "pin",
#     "balance": 0,
#     "history": []
# }


# save_data("data")
# print("Account created successfully!")

# def login(data):
#     account = input("Account number: ")
#     pin = input("Enter pin:")


#     if account in data and data[account]["pin"] == pin:
#         print("Welcome", data[account]["name"])
#         return account

#     print("Invalid account or pin!")
#     return None


# def deposite(data, account):
#     amount = float(input("Enter deposit amount:  "))


#     if amount <= 0:
#         print("Invalid amount!")
#         return

#     data[account]["balance"] += amount

#     data[account]["history"].append({
#         "type": "Deposit",
#         "amount": amount,
#         "date": str(datetime.now())
#     })

#     save_data(data)
#     print("Money deposited successfully!")


# def withdraw(data, account):
#     amount = float(input("Enter withdraw amount:  "))

#     if amount <= 0:
#         print("Invalid amount!")
#     elif amount > data[account]["balance"]:
#         print("Insufficient balance!")
#     else:
#         data[account]["balance"] -= amount

#         data[account]["history"].append({
#             "type": "Withdrawl",
#             "amount": amount,
#             "data": str(datetime.now())
#         })

#         save_data(data)
#         print("withdrawal successfully!")

# def check_balance(data,account):
#     print("Available Balance:")
#     data[account]["balance"]

# def transfer(data, account):
#     receiver = input("Receiver account number:")


#     if receiver not in data:
#         print("Receiver not found!")
#         return

#     if receiver == account:
#         print("Cannot transfer to same account!")
#         return

#     amount = float(input("Enter transfer amount: "))

#     if amount <= 0:
#         print("Invalid amount!")
#         return

#     if amount > data[account]["balance"]:
#         print("Insufficient balance!")
#         return

#     data[account]["balance"] -= amount
#     data[receiver]["balance"] += amount

#     data[account]["history"].append({
#         "type": "Transfer",
#         "amount": amount,
#         "to": receiver 
#     })

#     data[receiver]["history"].append({
#         "type": "Receiver",
#         "amount": amount,
#         "from": account
#     })

#     save_data(data)
#     print("Transfer successful!")

# def transaction_history(data, account):
#     print("\nTRANSACTIONHISTORY")

#     for item in data[account]["history"]:
#         print(item)


# def main():
#     data = load_data()

#     while True:
#         print("\n===== BANK MANAGEMENT SYSTEM =====")
#         print("1. Create Account")
#         print("2. Login")
#         print("3. Exit")

#         choice = input("Enter history:")

#         if choice == "1":
#             create_account(data)

#         elif choice == "2":
#             account = login(data)


#         if account:
#             while True:
#                 print("\n===== ACCOUNT MENU =====")
#                 print("1. Deposit")
#                 print("2. withdraw")
#                 print("3. Check Balance")
#                 print("4. Tranfer Money")
#                 print("5. Transaction History")
#                 print("6. Logout")

#                 option = input("Select option:")

#                 if option == "1":
#                     "deposit"(data, account)

#                 elif option == "2":
#                     withdraw(data, account)

#                 elif option == "3":
#                     check_balance(data,account)

#                 elif option == "4":
#                     transfer(data, account)

#                 elif option == "5":
#                     transaction_history(data, account)

#                 elif option == "6":
#                     break

#                 else:
#                     print("Invalid choice!")

#         elif choice == "3":
#             print("thank you for using our bank!")
#             break

#         else:
#             print("Invalid choice!")

# if __name__ == "__main__":
#     main()



# num = int(input("Enter a number:"))

# temp = num
# count = 0
# total = 0
# largest = 0
# smallest = 9
# even = 0
# odd = 0
# reverse = 0

# while temp > 0:
#     digit = temp % 10

#     count +=1
#     total += digit

#     if digit > largest:
#         largest = digit

#     if digit < smallest:
#         smallest = digit

#     if digit % 2 ==0:
#         even += 1
#     else:
#         odd += 1

#     reverse = reverse * 10 + digit

#     temp //= 10


#     print("\n-----NUMBER ANALYSIS-----")
#     print("Original Number:", num)
#     print("Total Digits:", count)
#     print("Sum of digits:", total)
#     print("Largest digit:",largest)
#     print("smallest digit:",smallest)
#     print("Even digits:", even)
#     print("odd digits:", odd)
#     print("Reverse number:", reverse)


#     if num == reverse:
#         print("palindrome number ")
#     else:
#         print("not palindrome number ")

# num = int(input("Enter a number"))

# largest = - 1
# second = -1

# while num > 0:
#     digit = num % 10

#     if digit > largest:
#         second = largest
#         largest = digit

#     elif digit > second and digit != largest:
#         second = digit

#     num = num // 10

#     print("Largest digit:", largest)
#     print("Second largest digit:", second)



# num = int(input("Enter a number"))

# total = 0

# for i in range(1, num):
#     if num % i == 0:
#         total = total +i

# if total == num:
#     print("Perfect Number")
# else:
#     print("Not a perfect Number")


EMPLOYEES = []
while True:

    print("\n=====EMPLOYEE PAYROLL SYSTEM=====")
    print("1. add employee")
    print("2. view employee")
    print("3. calculate salary")
    print("4. search employee")
    print("5. Exite")





































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































































