# a = int(input("enter your first number "))
# b = int(input("Enter your second number"))
# c = int(input("Enetr your third number"))

# if a >= b and a >= c:
#     print("Largest number is :", a)

# elif b >= a and b >= c:
#     print("largest number is :", b)

# else:
#     print("Largest number is :", c)



#    check whether a year is leap year or not

# year = int(input("Enter a year:"))
# if year % 400 == 0:
#     print("leap year")

# elif year % 100 == 0:
#     print("Not a leap year")

# elif year % 4 == 0:
#     print("leap year")

# else:
#     print("not a leap year ")

# creat a simple calculator using if-elif-else

# a = float(input("Enter your first number"))
# b = float(input("Enter your second number"))

# print("select opretion:")
# print("1. Addition (+)")
# print("2. Subtraction (-)")
# print("3. Multiplication (*)")
# print("4. Division (/)")

# choice = input("Enter your chice ")

# if choice == "1":
#     result = a + b
#     print("Addition=",result)

# elif choice == "2":
#     result = a - b
#     print("Subtraction=",result)

# elif choice == "3":
#     result = a*b
#     print("Multiplication=",result)

# elif choice == "4":
#     if b != 0:
#         result = a/b
#         print("Division:",result)

#     else:
#         print("cannot dinidet by zero ")

# else:
#     print("invalid choice:")

# # find the sum of all digits of a number 

# num = int(input("Enter a number"))

# total = 0
# temp = num

# while temp > 0:
#     digit = temp% 10
#     total = total+digit
#     temp = temp // 10

#     print("sum of all digits:", total)
# check positive, negetive or zero 
# num = int(input("Enter number:"))

# if num >0:
#     print("Positive")
# elif num < 0:
#     print("Negetive")
# else:
#     print("Zero")

# find smalllest number

# a = int(input("Enter first number:"))
# b = int(input("Enter second number:"))
# c = int(input("Enter third number:"))

# if a<b and a<c:
#     print("SSmallest:",a)
# elif b<a and b<c:
#     print("Smallest:",b)
# else:
#     print("Smallest:",c)

# count digit in a number 

# num = int(input("Enter number:"))
# count = 0

# while num > 0:
#     num = num // 10
#     count +=1

# print("Total digit:", count)

# sum of even digits 

# num = int(input("Enter number:"))
# total = 0

# while num > 0:
#     digit = num % 10

# if digit % 2 == 0:
#     total += digit

#     num = num // 10

# print("Sum of even digit:", total)

# num = int(input("Enter a number:"))

# temp = num

# count = 0
# total = 0
# largest = 0
# smallest = 0
# even_count = 0
# odd_count = 0
# reverse = 0

# while temp > 0:

#     digit = temp % 10

#     count += 1
#     total += digit

#     if digit > largest:
#         largest = digit

#     if digit < smallest:
#         smallest = digit

#     if digit % 2 == 0:
#         even_count += 1
#     else:
#         odd_count += 1

#     reverse = reverse * 10 + digit

#     temp = temp // 10

#     print("Total digit:", count)
#     print("Sum of digits:", total)
#     print("Largest digit:", largest)
#     print("Smallest digit:", smallest)
#     print("Even digits:", even_count)
#     print("Odd digits:", odd_count)
#     print("Reverse number:", reverse)


# print("===== NUMBER UTILITY PROGRAM =====")

# while True:

#     print("\n1. Count Digits")
#     print("2. Sum of Digits")
#     print("3. Reverse Number")
#     print("4. Largest Digit")
#     print("5. Smallest Digit")
#     print("6. Even and Odd digit Count")
#     print("7. Check Palindrome")
#     print("8. Check Armstrong number")
#     print("9. Check Prime Number")
#     print("10. Exit")

#     choice = input("Enter your choice:")

#     if choice == "1":
#         num = int(input("Enter number:"))
#         temp = num
#         count = 0

#         while temp > 0:
#             digit = temp % 10
#             count += 1
#             temp = temp // 10

#         print("Total digits:", count)

#     elif choice == "2":

#         num = int(input("Enter number:"))
#         temp = num
#         total = 0

#         while temp > 0:
#             digit = temp % 10
#             total += digit
#             temp = temp // 10

#         print("Sum of digitd:", total)

#     elif choice == "3":

#         num = int(input("Enter number:"))
#         temp = num
#         reverse = 0

#         while temp > 0:
#             digit = temp % 10
#             reverse = reverse * 10 + digit
#             temp = temp // 10

#         print("Reverse:", reverse)

#     elif choice == "4":

#         num = int(input("Enter number:"))
#         temp = num
#         largest = 0

#         while temp > 0:
#             digit = temp % 10

#             if digit > largest:
#                 largest = digit

#             temp = temp // 10

#         print("Largest digit:", largest)

#     elif choice == "5":

#         num = int(input("Enter number:"))
#         temp = num
#         smallest = 9

#         while temp > 0:
#             digit = temp % 10

#             if digit < smallest:
#                 smallest = digit

#             temp = temp // 10

#         print("Smallest digit:", smallest)

#     elif choice == "6":

#         num = int(input("Enter number:"))
#         temp = num
#         even_count = 0
#         odd_count = 0

#         while 


# num = int(input("Enter a number"))

# temp = num 
# digit_count = 0
# digit_sum = 0
# even_count = 0
# odd_count = 0
# largest = 0
# reverse = 0

# while temp > 0:

#     digit = temp % 10

#     digit_count += 1
#     digit_sum += digit

#     if digit % 2 == 0:
#         even_count += 1
#     else:
#         odd_count += 1

#     if digit > largest:
#         largest = digit

#     reverse = reverse * 10 + digit

#     temp = temp // 10

#     print("\n----- Number Analysis -----")
# print("Original number:", num)
# print("Total digits:", digit_count)
# print("Sum of digits:", digit_sum)
# print("Even digits:", even_count)
# print("Odd digits:", odd_count)
# print("Largest digit:", largest)
# print("Reverse number:", reverse)

# if num == reverse:
#     print("palindrome number ")
# else:
#     print("not a polindrome number ")

# if digit_sum % 2 == 0:
#     print("digit sum is even ")
# else:
#     print("digit sum is odd")


# n = int(input("Enter a number:"))

# original = n 
# reverse = 0
# sum_digits = 0
# count = 0
# largest = 0
# smallest = 9


# while n > 0:
#     digit = n% 10

#     reverse = reverse * 10 + digit
#     sum_digits = sum_digits + digit
#     count = count + 1

#     if digit > largest:
#         largest = digit

#     n = n // 10

#     print("Original Number:", original)
#     print("Reverse:", reverse)
#     print("Number of digit:", count)
#     print("Sum of digits:", sum_digits)
#     print("Largest digit:", largest)
#     print("Smallest digit:", smallest)

# if original == reverse:
#     print(" it is a palindrome")
# else:
#     print("it is not a palindrome")



# name = input("Enter student name:")

# m1 = int(input("Enter marks of maths:"))
# m2= int(input("Enter marks of physics:"))
# m3 = int(input("Enter marks of chemistry:"))
# m4 = int(input("Enter marks of english:"))
# m5 = int(input("Enter marks of computer:"))

# total = m1 + m2 + m3 + m4 + m5
# percentage = total / 5

# print("\n ----- RESULT -----")
# print("Name:", name)
# print("Maths:", m1)
# print("Physics:", m2)
# print("Chemistry:", m3)
# print("English:", m4)
# print("computer:", m5)

# print("Total:", total)
# print("Parcentage:", percentage)

# if percentage >= 90:
#     print("Grade: A+")
# elif percentage >= 80:
#     print("Grade: A")
