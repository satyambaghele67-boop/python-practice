# loop:

#    for loop, while loop


# for i in range (50):
#     print(i,"hello world")

# range (start, stop, atep)

# start : loop kaha  se start hoga 
#stop: loop kaha par rukenga 
#step: loop kitne step aage jayenga ya piche aayenga 


# 0-10

# for i in range(1,11):
#     print(i)
# for i in range(10,0,-1):
#     print(i)

# a = "10"
# b = "5" 
# result = a+b
# print(result)
# print(type(result))
# print(f" my name is don ")



# name = "Satyam"
# print(f"My name is {name}")

# age = 19
# print(f"My age is {age}")

# a = 10
# b = 20
# print(f"Total = {a+b}")

# name = "Satyam"
# marks = 450
# total = 500

# age = 22 

# if age >= 18:
#     print("you are eligible to vote")
# else:
#     print("you are not eligible")

# mark = 75

# if mark >= 90:
#     print("Grade A")
# elif mark >= 75:
#     print("Grade B")
# elif mark >= 60:
#     print("Grade C")
# elif mark >= 40:
#     print("Grade D")
# else:
#     print("fail.")

# number = int(input("Enter your number"))

# if number % 2 == 0:
#     print("Even number ")
# else:
#     print("Odd number")



# num = int(input("Enter your numer"))

# if num % 2 == 0:
#     print("the number is even number")
# else:
#     print("the number is the number of odd number")


# num = int(input("enter your number"))

# if num <= 0:
#     print("nathing ")
# else:
#     print("somthing")


# a = int(input("Enter your first number"))
# b = int(input("Enter your second number"))
# c = int(input("Enter your third number"))

# if a>b and a>c :
#     print("A is largest number ")

# elif b>a and b>c :
#     print("B is largest number")

# else:
#     print("C is latrgest number")



# a = int(input("Enter your first number "))
# b = int(input("Enter your second number "))
# c = int(input("Enter your thord number "))
# d = int(input("Enter your 4TH number "))
# e = int(input("enter your 5th number "))

# if a>b and a>c and a>d and a>e :
#     print("A is the largest number ")
# elif b>a and b>c and b>d and b>e:
#     print("B is the largest number")
# elif c>a and c>b and c>d and c>e:
#     print("C is the largest number")
# elif d>a and d>b and d>c and d>e:
#     print("D is the largest number")
# else:
#     print("E is the largest number")


# a = int(input("Enter your first number"))
# b = int(input("Enter your second number"))

# op = input("enter your opreters ( +, - , * , / , : )")

# if op == "+":
#     print(a+b)
# elif op == "-":
#     print(a-b)
# elif op == "*":
#     print(a*b)
# elif op == "/":
#     print(a/b)
# else:
#     print("invalid number or somthing")

# number = 1234567890098765432112345678909876543211235678900987654321
# number2 = 1234569098765432123456789098765432123456789098765432123456789098765432123456789

# print(number+number2)

# num1 = int(input("Enetr your first number"))
# num2 = int(input("Enter your second number"))

# if num1+num2:
#     print(num1+num2)
# elif num1-num2:
#     print(num1-num2)
# else:
#     print("your are a god ")

# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))

# print("1. Addition")
# print("2. Subtraction")
# print("3. Multiplication")
# print("4. Division")
# print("5. Floor Division")
# print("6. Modulus")
# print("7. Power")

# choice = int(input("Enter your choice: "))

# if choice == 1:
#     print("Addition:", num1 + num2)

# elif choice == 2:
#     print("Subtraction:", num1 - num2)

# elif choice == 3:
#     print("Multiplication:", num1 * num2)

# elif choice == 4:
#     if num2 != 0:
#         print("Division:", num1 / num2)
#     else:
#         print("Cannot divide by zero")

# elif choice == 5:
#     if num2 != 0:
#         print("Floor Division:", num1 // num2)
#     else:
#         print("Cannot divide by zero")

# elif choice == 6:
#     if num2 != 0:
#         print("Modulus:", num1 % num2)
#     else:
#         print("Cannot divide by zero")

# elif choice == 7:
#     print("Power:", num1 ** num2)

# else:
#     print("Invalid Choice")

# students = ["rahul", "aman", "priya","neha" ]

# for student in range(5):
#     print(student)

# product_name = input("Enter product Name:")
# price = int(input("Enter Product Price:"))
# quantity = int(input("Enter Quantity:"))

# total_amount = price*quantity
# discount = total_amount*10/100
# final_amount = total_amount - discount

# print("=====SHOPPING BILL=====")

# print("Product name :", product_name)
# print("Product Price:", price)
# print("Quantity:", quantity)
# print("Total Amount:", total_amount)
# print("10% Discount:", discount)
# print("FINAL AMOUNT:", final_amount)


# print("------------------------------------------")


# correct_password = 2006
# password = int(input("Enter your password:-"))

# while password != correct_password:
#     print("incrrect password , try again.")
#     password = int(input("Enter your password:- "))
#     print("login successful")



# correct_password = "2025"
# password = input("Enter password:")

# while password != correct_password:
#     print("incorrect password try again.")
#     password = input("Enter password:")

# print("login succefull")





# marks = int(input("Enter your marks 0 to 100 :- "))

# if marks >= 90 and marks <= 100:
#     print("  A+ Grade ")             
# elif marks >= 80 and marks <= 89:
#     print(" Grade A ")
# elif marks >= 70 and marks <= 79:
#     print(" Grade B ")
# elif marks >= 60 and marks <= 69:
#     print(" Grade C ")
# elif marks >= 40 and marks <= 59:
#     print("Grade D ")
# elif marks < 40 and marks >= 0:
#     print("fail")
# else:
#     print("invalid marks ")


# Initial_balance = 10000

# withdrawl = int(input("Enter withdrawl amount"))
# if withdrawl <= 0:
#     print("invalid")

# elif withdrawl % 100 != 0:
#     print("Amount 100 ke nultiple me nhi hai  ")

# elif withdrawl > Initial_balance:
#     print("insufficiant balance")

# else:
#     print("withdrawl successfull!")
#     remaining_balance = Initial_balance-withdrawl
#     print("remaining_balance:", remaining_balance)





# unit = int(input("enter unit :- "))

# if unit >=0 and unit <= 100:
#     bill = (unit*5)
# elif unit <= 200:
#     bill = (100*5) + (unit-100)*7
# else:
#     bill = (100*5) + (100*7) + (unit-200)*10


# print("total electricity bill:", bill)




# for i in range (1,6):
#     break
#     print(i)

# for i in range (1,6):
#     if i == 3:
#         continue
#     print(i)

# for i in range(1,6):
#     if i==3 or i == 2:

#         continue
#     print(i)
    
# for i in range (1,6):
#     if i == 3:
#         pass
#     else:
#         



# username = ("admin")
# password = ("python123")

# enter_username = input("Enter username :- ")
# enter_password = (input("Enter password :- "))

# if username == enter_username:
#     if password == enter_password:
#         print("login successfull!")
#     else:
#         print("invalid password")
# else:
#     print("invalid username")





# age = int(input("enter your age: "))
# tickets = int(input("enter number of ticket: "))

# print("1. morning ticket")
# print("2. evening ticket")

# choise = int(input("enter your choise: "))

# morning_price = 120
# evening_price = 180

# if choise == 1:
#     print("morning ticket")

#     if age < 12:
#         print("Total bill:", (morning_price * 50 / 100) * tickets)

#     elif age >= 60:
#         print("Total bill:", (morning_price * 70 / 100) * tickets)

#     else:
#         print("Total bill:", morning_price * tickets)

# elif choise == 2:
#     print("evening ticket")

#     if age < 12:
#         print("Total bill:", (evening_price * 50 / 100) * tickets)

#     elif age >= 60:
#         print("Total bill:", (evening_price * 70 / 100) * tickets)

#     else:
#         print("Total bill:", evening_price * tickets)

# else:
#     print("invalid choice")





# a= int(input("enter first side:- "))
# b = int(input("Enter second side:- "))
# c = int(input("Enter third side:- "))

# if a+b <= c or a+c <= b or b+c <= a:
#     print("invalid triangle")
# elif a==b == c:
#     print("Equilateral Triangle")
# elif a== b or b==c or a==c:
#     print("Isosceles Triangle")
# else:
#     print("Scalene Triangle")


# user_name = input("Enter user_name:- ")
# password = (input("Enter password:- "))

# if user_name == "admin" and password == "1234":
#     print("Login Successful")
# elif user_name != "admin" and password == "1234":
#     print("Wrong user_name")
# elif user_name == "admin" and password != "1234":
#     print("Wrong password")
# else:
#     print("Invalid User_name and password")






# num = int(input("Enter  your number"))

# if num % 2 == 0:
#     print("Even number")
# else:
#     print("odd number")



# check even our odd number

# num = int(input("Enter your number:- "))

# if num % 2 == 0:
#     print("Even number")
# else:
#     print("odd number")


# largest of three number

# num = int(input("Enter number :- "))

# if num >0:
#     print("Positive Number")
# elif num<0:
#     print("Negative Number")
# else:
#     print("Zero")


# num = int(input("Enter a number"))

# for i in range(1,11):
#     print(num, "x", i, "=" , num*i)


# num = int(input("Enter a number :- "))

# sum = 0

# for i in range( 1,  num + 1 ):
#     sum = sum + i

# print("sum = ", sum)


# with argument with return 

# def add(a,b):
#     return a+b
# result = add(3,2)
# print(result)


# function with default argument 

# def greet(name = "Guys"):
#     print("hello",name)

# greet("rahul")

# 5! = 5x4x3x2x1



# def factorial(num):
#     fact = 1
#     i = 1

#     while i <= num:
#         fact = fact * i
#         i = i + 1

#     return fact
# print(factorial(6))

#armstrong number
#153
#num = 3
#1=1
#5=125
#3=27



# def is_armstrong(num):

#     original = num
#     temp = num
#     count= 0
#     total = 0

#     while temp >0:
#         count = count+1
#         temp = temp // 10
#     temp = num


#     while temp >0:
#         digit = temp % 10
#         total = total + digit ** count

#         temp = temp // 10


#     if original == total:
#         print("Armstrong number")
#     else:
#         print("not Armstrong number")

# is_armstrong(153)


# def factorial():
#     num = int(input("Enter a number: "))
#     fact = 1

#     for i in range (1, num + 1):
#         fact = fact * i

#     print("factorial =",fact)
# factorial()     


# num = int(input("Enter your number :- "))
# fact = 1
# for i in range (1, num+1):
#     fact = fact*i
# print("factorial==", fact)

# def add (a,b):
#     return a+b
# x = int(input("Enetr your first number:- "))
# y = int(input("Enter your second number:- "))


# result = add(x,y)
# print("Addition = ", result)


# def check(num):
#     if num % 2 == 0:
#         return "Even number"
#     else:
#         return "Odd number"

# n = int(input("Enter your number:- "))
# print(check(n))

# import os
# import threading
# import datetime
# import webbrowser
# import subprocess
# import urllib.parse
# import tkinter as tk

# import speech_recognition as sr
# import pyttsx3
# import customtkinter as ctk

# from openai import OpenAI


# API_KEY = os.getenv("OPEN_API_KEY","")


# client = OpenAi(api_key=APL_KEY)if API_KEY
# else None

# ctk.set_appearance_mode("dark")
# ctk.set_default_color_theme("blue")

# engine = pyttsx3.init()
# engine.setProperty("rate",170)
# engine.setPropert("volume",1,0)

# voice_lock = threading.Lock()

# def speak(text):

#     print("JARVIS:",text)

#     with voice_lock:
#         engine.say(text)
#         engine.runAndWait()


#     try:

#         with sr.Microphone() as source:

#             print("Listening...")

#             recognizer.adjust_for_ambient_noise(
#                 source, duration=0.5
#             )

#             audio = recognizer.listen(
#                 source
#                 timeout=5
#                 phrase_time_limit=10
#             )

#             command = recognizer.recognize_google(
#                 audio,
#                 language="en-IN"
#             )

#             print("YOU:", command)

#             return command.lower()

#     except sr.WaitTimeoutError:
#         return""
#     except sr.UnknownValueError:
#         return""
#     except sr.RequestError:
#         return""
#     except Exception as error:
#         print("Microphone Error:", error)
#         return""

#     conversation = []

#     def ask_ai(question):

#         global conversation

#         if not client:
#             return "Sir, please configure your OpenAI API key."

#         try:

#             conversation.append({
#                 "role": "user",
#                 "content": question
#             })

#             conversation = conversation[-10:]

#             response = client.responses.create(
#                 modal = "gpt-5.1",
#                 instructions = (
#                     "You are JARVIS, a persnoal AI assistant."
#                     "Understand HINDI and English."
#                     "reply in the user's language."
#                     "Be frindly, intelligent and concise."

#                 ),
#                 input=conversation
#             )

#             answer = response.output_text

#             conversation.append({
#                 "role": "assistant",
#                 "contact": answer
#             })

#             return answer 

#         except Exception as error:

#             print("AI ERROR:",error)
#             return "Sorry sir, AI service is not available."

# def run_command(command):
#     if "open google" in command:

#         webbrowser.open("https://google.com")
#         return "Opening Google."

#     elif "Open youtube" in command:
#         webbrowser.open("https://youtube.com")
#         return "Opening Youtube."

#     elif "open notepad" in command:

#         subprocess.Popen(["notepad.exe"])
#         return "Opening Notepad."

#     elif "open caculator" in command:

#         subprocess.Popen(["calc.exe"])
#         return "Opening Caculator."

#     elif "open browser" in command:

#         webbrowser.open("https://google.com")
#         return"Opening browser."

#     elif "time" in command:

#         now = datetime.datetime.now()
#         return "Current time is " + now.strftime("%|:%M%p")

#     elif "date" in command:

#         today = datetime.datetime.now()
#         return "Today's date is" + today.strftime("%d%B%Y")

#     elif command.startswith("search"):

#         query = command.replace("search", "", 1).strip()

#         if query









