
# count digits 
# sum of digits
# product of digits 
# reverse number 
# palindrome
# prime number
# factorial 
# armstrong
# perfect number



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


# check prime number
# number = 36

# i = 2  
# is_prime = True

# if number <= 1:
#     is_prime = False


# while i < number:
#     if number % i == 0:
#         is_prime = False
#         break

#     i  = i +1

# if is_prime:
#     print("prime number")
# else:
#     print("Not A prime number")





# num = 26


# if num <= 1:
#     print("not a prime number")
# else:
#     i = 2

# while i< num:
#     if num % 1 == 0:
#         break

#     i = i=1

#     if i == num:
#         print("prime number ")

#     else:
#         print("not a prime number")





# print all prime numbers from 1 to 100 

# num = 2 

# while num <= 100:

#     i = 2

#     while i < num:
#         if num % i ==0:
#             break
#         i = i+1

#     if i == num:
#         print(num,end=" ")

#         num = num +1


#arm stron

# aaisa number jiske har digirt ki power , total digits ke barabr ho 
# our unka sum orignal number ke equal ho 

# num = 153

# orignal = num
# temp = num
# total  = 0

# count = 0

# while temp > 0:
#     count = count+1
#     temp = temp//10


# temp = num

# while temp > 0:
#     digit = temp % 10
#     total = total + digit ** count
#     temp = temp // 10

# if orignal == total:
#     print("armstrong number")
# else:
#     print("not armstromg number")

# count the digits  of a number 
# calculate the sum of alll digits 

#num = 153



# num = 153
# count = 0
# total = 0

# while num > 0:
#     digit = num % 10
#     count = count + 1
#     total = total + digit
#     num = num // 10

# print("count:", count)
# print("sum:", total)

#reverse our given number 
# find smallest digit in a number 
# find largest digit in a number  
# check number is prime our not 
# find the GCD of two numer 
# find lcm of two number 


# n = 789456

# reverse = 0

# while n>0:
#     digit = n % 10
#     reverse = reverse*10+digit
#     n = n//10

#     print("Reverse number=",reverse)

# n = 7654321
# smallest =9
# while n >0:
#     digit = n % 10

#     if digit < smallest:
#         smallest = digit


#     n = n // 10

# print("Smallest digit=",smallest)

# n = 1579798

# largest = 0

# while n >0:
#     digit = n % 10

#     if digit > largest:
#         largest = digit

#     n =n// 10

#     print("Largest digit is:", largest)

# n = 7

# if n > 1:
#     for i in range(2,n):
#         if n % i == 0:
#             print("Not a prime number")
#             break
#         else:
#             print("Prime number")


# num = int(input("Enter your number"))


# temp = num 
# original = num

# count = 0
# total = 0
# largest = 0
# even_count = 0
# reverse =0


# while temp > 0:
#     digit = temp % 10
#     # last digit extract

#     count = count +1
#     # count total digits

#     # sum of digits 
#     total = total+digit

#     #find the largest number 
#     if digit > largest:
#         lsrgest = digit

#         # count even digits
#         if digit % 2 == 0:
#             even_count * 10 + digit

#             #remove then last digit
#             temp = temp // 10
#             print("total digits", count)
#             print("sum of digit", total)
#             print("largest digit", )


# num = int(input("Enter your number"))

# temp = num 
# original = num

# count = 0
# total = 0
# largest =0 
# even_count = 0
# reverse = 0

# while temp > 0:
#     count = count + 1

#     total = total + "digit"

#     if "digit" > largest:
#         largest = "digit"

# frequency of a digit in number 

# num = int(input("enter your number"))
# search = int(input("enter digit to check "))

# count = 0

# while num > 0:

#     digit = num % 10

#     if digit == search:
#         count = count + 1

#         num = num // 10

#     print("frequency :", count)
