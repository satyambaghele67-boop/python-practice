# #num = 1 

# #for i in range (1,6): 
# #     for j in range (i):
# #         print(num,end=" ")
# #         num = num +1 
# #     print()


# # #binary triangle 

# for i in range(1, 6):
#     for j in range (i):
#         print((i + j + 1 ) % 2 , end = " ")
#     print()


# 6 rows our 6 coloum ka star wala square print karna hai 
# har row me row number ko ripite karo 
# full piramide print karo 
# enverted p       
# diomand pattern banao 


# diomand pattern 
# for i in range(1, 6):
#     for j in range(6 - i):
#         print(" ", end = "")
#     for k in range(2 * i - 1):
#         print("*", end = "")
#     print()

# for i in range(1, 6):
#     for j in range(6 -i ):
#         print(" ", end = "")
#     for k in range(2 * i - 1):
#         print("*", end = "")
#     print()

# import random

# n = random.randint(1,100)
# guess = int(input("Guess number:" ))

# if guess ==n:
#     print("you win!")
# else:
#     print("correct number:")



# for i in range(1,6):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# for i in range(5,0,-1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# for i in range(5):
#     for j in range(5):
#         print(j,end=" ")
#     print()

# for i in range(1,6):
#     print(" " * (5-i)+"*"*i)


# n = 1
# for i in range(1,12):
#     for j in range(i):
#         print(n, end=" ")
#         n += 1
#     print()

# for i in range(1,6):
#     for j in range(1,i+1):
#         print(i*j,end=" ")
#     print()

# for i in range(5):
#     for j in range(5):
#         if i==j or i+j == 4:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#         print()

# for i in range(1,6):
#     print("*"*i+ " "*(10-2*i)+"*"*i)
# for i in range(4,0,-1):
#     print("*"*i+" "*(10-2)+"*"*i)


# for i in range(1,6):
#     for j in range(1,i+1):
#         print((i+j)%2,end=" ")
#     print()

# ////////
# n = int(input("enter number:"))
# rev = 0
# while n >0:
#     rev = rev*10+n%10
#     n = n//10
#     print("Revers:",rev)

# for i in range(1,6):
#     print("*"*i)

# for i in range(1,6):
#     print(" "*(5-i)+"*"*(2*i-1))


# for i in range(4,0,-1):
#     print(" "*(5-i)+"*"*(2*i-1))

# for i in range(1,21):
#     if i % 2==0:
#         print(i,"Even")
#     else:
#         print(i,"odd")



















