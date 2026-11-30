# # # for i in range(6):
# # #     for j in range(6):
# # #         print("*", end =" ")
# # #     print()


# # # hollow  diamond pattern 
# # n= 5 

# # for i in range(1, n+1):
# #     for j in range(n-1):
# #         print(" ",end ="")
        
# #     for j in range(2*i-1):
# #         if i == 1 or j == 0 or j ==2 *i-2:
# #             print("*", end = "")
# #         else:
# #             print(" ", end = "")
# #     print()

# n = 6

# # Top half
# for i in range(1, n + 1):
#     spaces = " " * (n - i)
#     if i == 1:
#         print(spaces + "*")
#     else:
#         print(spaces + "*" + " " * (2 * i - 3) + "*")

# # Bottom half
# for i in range(n - 1, 0, -1):
#     spaces = " " * (n - i)
#     if i == 1:
#         print(spaces + "*")
#     else:
#         print(spaces + "*" + " " * (2 * i - 3) + "*")



# for i in range(n, 0 , -1):
#     for j in range(n-1):
#         print(" ", end = "")
#     for k in range(2*i-1):
#         if i == n or k == 0 or k == 2*i-2:
#             print("*", end = "")
#         else:
#             print(" ", end = "")
#     prin


# butterfly pattern
# n = 5 
# for i in range(1, n+1):
#     for j in range(i):
#         print("*", end = "")

#     for j in range(2*(n-i)):
#         print(" ", end = "")

#     for j in range(i):
#         print("*", end = "")

#         print()

#     for i in range(n-1, 0, -1):
#         for j in range(i):
#             print("*", end = "")

#     for j in range(2*(n-i)):
#         print(" ", end = "")

#     for j in range(i):
#         print("*", end = "")

#     print()
        
   # 1 se 100 tak ki series me 7 se divisible numbers print karna hai 
# menu driven calculater 
# guss the number game 

#menu driven calculator

#  gusse the number game 

# import random 

# secret_number = random.randint (1,100)

# attempts = 0 

# while True:

#     guess = int(input("enter your guess number "))

#     attempts = attempts + 1 

#     if guess < secret_number:
#         print("Too Low ! , try a bigger number ") 
#     elif guess > secret_number:
#         print("Too high ! , try a smaller number ")
#     else:
#         print("Congratullation ! you guessed correctl")
#         print("secret number" , secret_number)
#         print("total numberattempts :" , attempts)
#         break

 #
# for i in range(1,10):
#     for j in range(1, i+1):
#         print(chr(64+j), end=" ")
#     print()


# name = input("Enter your name:")
# age = int(input("Enter your age:"))
# print("hello",name)
# print("Your age is",age)
# print("Welcome to Python!")

# import random
# num = random.randint(1,100)
# print("Lucky Number Game!")
# print("your lucky number is:",num)
# print("have a nice day!")

# for i in range(1,11):
#     print("python is Awesome!",i)


#     print ("coding complete!")

# print("===== STUDENT RESULAT SYSTEM =====")


# name = input("enter your first name:")
# maths = int(input("enter maths marks:"))
# science = int(input("enter science marks:"))
# english = int(input("enter english marks:"))


# total = maths + science + english
# percentage = total/3


# print("\n===== STUDENT REPORT =====")
# print("Name:",name)
# print("Total marks:",total)
# print("Percentage:",percentage,"%")




# if percentage >= 60:
#     print("resulat: first Division")
# elif percentage >= 45:
#     print("resulat: second division")
# elif percentage >= 35:
#     print("resulat:third division")
# else:
#     print("Fail")



# print("=====THANK YOU =====")

# balance = 5000

# print("=====ATM MACHINE =====")
# print("1. check balance")
# print("2. deposite money")
# print("3. withdraw money")
# print("4. exit")


# while True:
#     choice = input("\nEnter your choice")


#     if choice =="1":
#         print("your balance:",balance)

#     elif choice == "2":
#         amount = int(input("enter deposit amount:"))
#         balace += amount
#         print("money deposited succefully!")


#     elif choice == "3":
#         amount = int(input("enter withdrawal amount:"))
#         if amount <= balace:
#             balace -= amount
#             print("please collect your cash")
#         else:
#             print("insufficient balance")

#     elif choice == "4":
#         print("thank you for using ATM!")
#         break
#     else:
#         print("invalid choice!")


# password = "1234"


# user = input("Enter password:")

# if user == password:
#     print("login successfull!")
#     print("welcome to python")
# else:
#     print("wrong password!")


#     print("thank you")


# number = [10,20,30,40,50]
# total = sum(number)
# average = total / len(number)


# print("Number:",number)
# print("Total:",total)
# print("Average:",average)

# for i in range(1,11):
#     square = i*i
#     print(i, "=", square)

import random


# secret = random.randint(1,20)
# guess = int(input("Guess a number:"))
# if guess == secret:
#     print("Correct Guess!")
# elif guess < secret:
#     print("TOO LOW!")
# else:
#     print("too high!")
#     print("Number was:", secret)
#     print("Game Over!")


# students = ["rahul", "aman", "ravi", "sohan"]
# marks = [85,90,75,95]
# for i in range(len(students)):
#     print("Students:", students[i])
#     print("Marks:", marks[i])
#     if marks[i] >= 90:
#         print("Grade:A")
#     else:
#         print("Grade:B")
#     print("Result completed!")

# fruits = ["Apple", "Mango", "Banana"]
# new_fruit = input("Enter a fruit:")


# fruits.append(new_fruit)


# print("Update Fruit List:")
# for fruit in fruits:
#     print(fruit)


# print("Total Fruits:", len(fruits))
# print("List updateed successfully!")



# import math 

# num = int(input("Enter a number"))
# result = math.factorial(num)
# print("Factorial is:", result)

    # num = int(input("Enter number:"))
    # if num % 2 ==0 :
    #     print("Even number")
    # else:
    #     print("Odd number")


# name = "satyam"
# age = 20 


# print("my name is",name)
# print("my age is",age)



# if age >= 18:
#     print("you are an adult")
# else:
#     print("you are a minor")


# num = int(input("enter a number"))


# if num% 2 ==0:
#     print("even number")
# else:
#     print("odd number")


# a = 10
# b = 20 
# c = 30 

# total = a+b+c 
# print("total is:",total)

# name = input("enter student name:")
# m1 = int(input("enter marks 1:"))
# m2 = int(input("enter marks 2:"))
# m3 = int (input("enter marks 3:"))
# total = m1 +m2+m3
# avg = total/3 
# print("student:", name)
# print("total marks:", total)
# print("Average:", avg)
# if avg>=40:
#     print("result: pass ")
# else:
#     print("result: fail")



# a = int(input("enter first number"))
# b = int(input("enter second number"))
# print("addition:",a+b)
# print("subtraction:",a-b)
# print("muliplication:",a*b)
# print("division:",a/b)
# print("calculatrion completed")
# secret = 7 
# guess = int(input("Guesss a number:"))
# if guess == secret:
#     print("correct guess!")
# elif guess > secret:
#     print("TOO HIGH!")
# else:
#     print("TWO LOW!")
#     print("secret number:",secret)
#     print("game over!")



# balance = 5000
# print("WELCOME TO OYTHON BANK")
# print("1. check balace ")
# print("2. deposit money")
# print("3. withdraw money")
# print("4. Exit")

# while True:
#     choice = int(input("enter your choice"))

#     if choice == 1:
#         print("your balace:", balance)
#     elif choice == 2:
#         amount = int(input("enter deposit amount:"))
#         if amount >0:
#             balance += amount
#             print("money deposited successuflly")
#         else:
#             print("invaild Amount")
#     elif choice == 3:
#         amount = int(input("enter withdraw amount:"))
#         if amount >0 and amount <= balance:
#             balance -= amount
#             print("plrase collect your money")
#         else:
#             print("insufficient balance")


#     elif choice == 4:
#         print("thank you for banking")
#         break

#     else:
#         print("invalid choice")


#         print("final balance:",balance)
#         print("visit again")



# import random
# choices = ["rock", "paper", "scissors"]
# player_score = 0
# computer_score=0

# print("=== BATTLE GAME===")

# for round in range(1,6):
#     print("\n round:",round)
#     player = input("choose rock, paper, scissors").lower()
#     computer = random.choice(choices)
#     print("computer chose:", computer)
#     if player not in choices:
#         print("invalid choice!")
#         continue
#     if player == computer:
#         print("Mach Draw!")
#     elif (player == "rock" and computer== "scissors")or\
#     (player == "paper" and computer == "rock")or\
#     (player == "scissors" and computer == "paper"):
#         print("you win this round!")
#         player_score += 1
#     else:
#         print("computer won this round!")
#         computer_score +=1


#         print("\n===FINAL RESULAT===")
#         print("your score:",player_score)
#         print("computer score:", computer_score)

#         if player_score > computer_score:
#             print("YOU ARE THE CHAMPION!")
#         elif player_score < computer_score:
#             print("COMPUTER IS THE CHAMPION!")
#         else:
#             print("MATCH DR



































































































































































































































