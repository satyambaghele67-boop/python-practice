# object 
# class ki helps se banaya gya actual desing


# object class ka instace hota hai 

# class banti hai:
# veriable our functions se milke 

# class car:

#     brand = "BMW"
#     color = "black"

#     def start(self):
#         print("car started")


#     # object 
#     # objectname = ClassName()

# car1 = car()
# car2 = car()
# car3 = car()
# print(car1.brand)
# print(car1.color)

# car1.start()


# class Student:

#     name = "amit"
#     age = 24



# Student1 = Student()

# print(Student1.name)


# what is constructor???
# constructor is special metherd jo object create karte hi automaticlly call ho jati hai 

# python me constructor use karne ke liye 
# __init__()

# class Student:

#     def __init__(self):
#         print("constructor called")

# student1 = Student()

# type of constructor
# default constructor 
# constructor with parameter 


# class create kar rahe hai 
# class Student:

#      def __init__(self,name,age):
#         self.name = name
#         self.age = age

# # object create kar rahe hai 
# s1 = Student("rahul",20)
# s2 = Student("amit",24)
# print(s1.name)
# print(s1.age)

# print(s2.name)
# print(s2.age)


# class 
# object
# constructor
# __init__



# self:

# class Student:

#     def __init__(self,name,city,age):
#         self.name = name
#         self.age = age
#         self.city = city


# self.name = curent object ka name
#  self.age = current object ki age 

# name = constructor ko milne wala perameter 
# age = cunstructor ko milne wala parameter 


# class Mobile:
#     def __init__(self,brand,price,color):
#         self.brand = brand
#         self.price = price
#         self.color = color


#     def show_details(self):
#         print("brand:",self.brand)
#         print("price:",self.price)
#         print("color:",self.color)


# m1 = Mobile("apple","120000","black")

# m1.show_details()


# class Employee:
#     def __init__(self,name,salery):
#         self.name = name
#         self.salery = salery


# emp1 = Employee("rahul",37878867)
# emp2 = Employee("sagar",1)


# print(emp1)
# print(emp2)

# instance variable vs class variable

# instance variable:
#instance variable vo variable hote hai jo har object ke lye sepretlly create hote hai 
#matlab har object ki apni value hoti hai 


# class Student:

#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# student1 = Student("sagar",20)


# class variable :
# ye class ke sabhi objects ke liye common hote hai 


# class student:
#     name = "amit"
#     age = 34


# import bpy
# import math


# bpy.ops.object.select_all(action ='SELECT')
# bpy.ops.object.delete(use_global=False)


# def mat(name,color):
#     m = bpy.data.materials.new(name)
#     m.diffuse_color = (*color,1)
#     return m

# skin = mat("skin",(1.0,0.68,0.52))
# hair = mat("Brown Hair",0.12,0.045,0.025)
# dress = mat("pink Dress",(1.0,0.12,0.45))
# white = mat("white",1,1,1)
# black = mat("black",(0.02,0.04,0.08))
# shoes = mat("shoes",(0.12,0.04,0.08))


# def sphere(name,loc,scale,material):
#     bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, location=loc)
#     obj = bpy.context.object
#     obj.name = name
#     obj.scale = scale
#     obj.data.materials.append(material)
#     obj.ops.object.shade_smooth()
#     return obj


# def cylinder(name, a, b,radius,material):
#     mid = [(a[i]+b[i])/2 for i in range(3)]
#     direction = [b[i]-a[i]for i in range(3)]
#     length = math.sqrt(sum(x*x for x in direction))
#     bpy.ops.mesh.primitive_cylinder_add(vertices=32, redius=radius, depth=length, locations=mid)
#     obj = bpy.context.object
#     obj.name = name
#     obj.data.materials.append(material)
#     obj.rotation_mode = 'QUATERNION'
#     obj.rotation_quaternion = (
#         (0,0,1)
#     )

#     obj.rotation_quaternion = (
#         __import__('mathutils').vector((0,0,1))
#         .rotation_differenc(__import__('mathutils').Vector(direction))
#     )
#     bpy.ops.object.shade_smooth()
#     return obj


# sphere("Face",(0,0,3.5),(0.65,0.5,0.75),skin)

# sphere("Hair",(0,0.08,3.95),(0.68,0.52,0.55),hair)
# sphere("balck Hair", (0,0.30,3.45),(0.68,0.35,0.85),hair)


# for x in [-0.25,0.25]:
#     sphere("Eye white",(x, -0.455,3.60),(0.13,0.07,0.16), white)
#     sphere("pupil",(x,-0.52,3.60),(0.065,0.04,0.09),black)


# sphere("Nose",(0,-0.51,3.42),(0.07,0.06,0.09),skin)

# sphere("Body",(0,0,2.45),(0.42,0.30,0.65),dress)
# sphere("Dress skirt",(0,0,1.95),(0.65,0.40,0.35),dress)

# cylinder("Neck",(0,0,2.95),(0,0,3.15),0.16,skin)

# left_arm = cylinder("Left Arm",(-0.35,0,2.75),(-0.85,0,2.25),0.13,skin)
# right_arm = cylinder("Right Arm", (0.35,0,2.75),(0.85,0,2.25),0.13,skin)


# sphere("Left Hand",(-0.85,0,2.25),(0.16,0.15,0.16),skin)
# sphere("Righth Hand",(0.85,0,2.25),(0.16,0.15,0.16),skin)


# for x in [-0.25,0.25]:
#     cylinder("Leg",(x,0,1.75),(x,0,0.65),0.14,skin)
#     sphere("Shoe",(x,-0.10,0.45),(0.23,0.35,0.13),shoes)


# right_arm.rotation_mode = 'XYZ'

# right_arm.rotation_euler[1] = 0
# right_arm.keyframe_insert(data_path="rotation_euler",frame=1)

# right_arm.rotation_euler[1] = 0.6
# right_arm.keyframe_insert(data_path="rotation_euler",frame=15)

# right_arm.rotation_euler[1] = -0.4
# right_arm.keyframe_insert(dtaa_path="rotation_euler",frame=45)

# right_arm.rotation_euler[1] = 0
# right_arm.keyframe_insert(data_path="rotation_euler",frame=45)


# bpy.ops.object.camera_add(location=(5,-9,3))
# camera = bpy.context.object
# camera.rotation_euler = (math.radians(80),0,math.radians(29))
# bpy.context.scene.camera = camera


# bpy.ops.object.light_add(type='AREA',location=(0,-5,7))
# light = bpy.context.object
# light.data.energy = 500
# light.data.shape = 'DISK'
# light.data.size = 5


# bpy.ops.mesh.primitive_plane_add(size=2000)
# ground = bpy.context.object
# ground.location.z = -0.05
# ground.data.materials.append(mat("Ground",(0.3,0.3,0.35)))


# scene = bpy.context.scene
# scene.frame_start =1
# scene.frame_end = 45
# scene.render.fps = 24
# scene.frame_set(1)


# print("3D Animated girl Created!")



# import json
# import os

# FILE = "finance_data.json"

# def load_data():
#     if os.path.exists(FILE):
#         with open(FILE,"r") as f:
#             return json.load(f)
#         return{"income":0,"expenses":[]}


# def save_data(data):
#     with open(FILE,"w")as f:
#         json.dump(data,f,indent=4)

# data = load_data()

# def add_income():
#     amount = float(input("Enter income:"))
#     if amount > 0:
#         data["income"] += amount
#         print("income added successfully!")


# def add_expense():
#     category = input("Expense category")
#     amount = float(input("Enetr amount:"))

#     if amount <= 0:
#         print("invalid amount!")
#         return

#     data["expense"].append({
#         "category":category,
#         "amount":amount
#     })
#     print("Expense added successfully!")

# def show_report():
#     total = sum(x["amount"] for x in data["expense"])
#     balance = data["income"] - total

#     print("\n-----FINANCE REPORT ------")
#     print("total income:",data["income"])
#     print("total Expensse:",total)
#     print("remaining balance:",balance)

#     print("\nExpense Details:")
#     for item in data["expenses"]:
#         print(item["category"],"$",item["amount"])


# def main():
#     while True:
#         print("\n=======SMART FINANCE MANAGER======")
#         print("1. add income")
#         print("2. Add expense")
#         print("3. view report")
#         print("4. Exit")

#         choice = input("Enter your choice")

#         if choice == "1":
#             add_income()
#         elif choice == "2":
#             add_expense()
#         elif choice == "3":
#             show_report
#         elif choice == "4":
#             save_data(data)
#             print("dara saved. goodbye!")
#             break
#         else:
#             print("invalid choice!")

#         save_data(data)

# main()




# import random
# import time

# player = {
#     "name":"",
#     "money":1000,
#     "energy":100,
#     "happiness":70,
#     "health":100,
#     "level":1,
#     "experience":0
# }

# inventory = []

# def slow_print(message):
#     print(message)
#     time.sleep(0.5)

# def show_status():
#     print("\n========PLAYER STATUS=========")
#     for key, value in player.items():
#         print(key.upper(),":",value)
#     print("inventry:",inventory)

# print("=========================================================================================")

# def work():
#     if player["energy"] < 20:
#         slow_print("Not enough energy! take some rest.")
#         return

#     jobs = ["data entry","delivery","freelancing","coding"]
#     job = random.choice(jobs)

#     salary = random.randint(200,700)


#     player["money"] += salary
#     player["energy"] -= 20
#     player["happiness"] +=5
#     player["experience"] += 20

#     slow_print(f"you worked as {job}!")
#     slow_print(f"you earned rs.{salary}")

# def sleep():
#     player["energy"] = min(100,player["energy"]+40)
#     player["health"] = min(100,player["health"]+10)
#     slow_print("you rested and recovered energy.")

# def shopping():
#     shop = {
#         "pizza":150,
#         "burger":100,
#         "headphone":500,
#         "book":200,
#         "gaming mouse":400
#     }


#     print("\n ==========SHOP============")

#     for item,price in shop.items():
#         print(item,":",price)

#     choice  = input("\n what do you want to buy!?")

#     if choice in shop:
#         price = shop[choice]


#         if player["money"] >= price:
#             player["money"] -= price
#             inventory.append(choice)
#             player["happines"] = min(100,player["happiness"]+10)

#             slow_print("purches successful!")
#         else:
#             slow_print("not enough money!")
#     else:
#         slow_print("item not avaliable.")


# def play_game():
#     if player["energy"] < 10:
#         slow_print("you are too tired to play!")
#         return


#     number = random.randint(1,5)


#     try:
#         guess = int(input("Guess a nmber between 1-5:"))
#     except ValueError:
#         print("Enter a valid number!")
#         return

#     player["energy"] -=10

#     if guess == number:
#         reward = 200
#         player["money"] += reward
#         player["happines"] = min(100,player["happines"]+15)
#         slow_print("Correct! you won rs. 200")
#     else:
#         slow_print(f"wrong! number was {number}")

# def random_event():
#     event = random.randint(1,4)

#     if event == 1:
#         reward = 300
#         player["money"] += reward
#         slow_print("Lucky day! you found rs. 300!")

#     elif event == 2:
#         player["happines"] = min(100,player["happines"]+10)

#         slow_print("you met an old friend!")

#     elif event == 3:
#         player["money"] = max(0,player["money"]-100)
#         slow_print("unexpected expense! rs. 100 spent.")

#     else:
#         player["energy"] = min(100,player["energy"]+15)
#         slow_print("you enjoyed a relaxing day!")

# def level_up():
#     if player["experience"] >= player["level"]*100:
#         player["experience"] -= player["level"]*100
#         player["level"]+= 1
#         slow_print("level up! congratulations!")

# def main():
#     print("="*40)
#     print("     virtual life simulator")
#     print("="*40)

#     player["name"] = input("enter your character name:")

#     slow_print("welcome"+player["name"]+"!")

#     while True:
#         print("""
#         =====================================main menu======================
        
#         1. check status
#         2. go to work
#         3. take rest
#         4. shopping
#         5. play mini game
#         6. random
#         7.exit game
        
#         ======================================================
#         """)

#         choice = input("choose your activity:")

#         if choice == "1":
#             show_status()

#         elif choice == "2":
#             work()
#             level_up()

#         elif choice == "3":
#             sleep()

#         elif choice == "4":
#             shopping()

#         elif choice == "5":
#             play_game
#             level_up

#         elif choice == "6":
#             random_event()

#         elif choice == "7":
#             print("thanks for playin!")
#             print("final money:", player["money"])
#             break
#         else:
#             print("invalid choice!")



# main()

        

# intance methord
#instance methord vo methord hota hai jo object ke data ke sath kaam karti hai 
# use instence methord kaha jata hai 


# class Student:
#     def __init__(self,name,age):
#         self.name =name
#         self.age = age

#     def show_details(self):

#         print("name",self.name)
#         print("age",self.age)


# student1 = Student("sunjay",20)
# student2 = Student("Aman",87)

# student1.show_details()
# student2.show_details()


# class methord


# class Student:
#     def __init__(self,name,age):
#         self.name =name
#         self.age = age

#     def show_details(self):

#         print("Age",26)

# s1 = Student("rahul",76)

# s1.show_details()



# @classmethord
#claas methord aaisis method hai jo
#class veriable ke data ko chnage karti hai 



# class Student:

#     school = "Abc school"

#     @classmethod
#     def change_school(cls,new_school):
#         cls.school = new_school

# Student.change_school("XYZ school")

# print(Student.school)


# # Static method
# # @staticmethod

# class Calcultor:

#     @staticmethod
#     def add(a,b):

#         return a+b
# result = Calcultor.add(10,29)
# print(result)


# #instance method: self
# #class method: cls @classmethod
# #static method : @staticmethod


from abc import ABC, abstractmethod


class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_details(self):
        print("name", self.name)
        print("age:", self.age)

class Student(Person):

    school_name = "satpuda colllage"

    def __init__(self, name, age, roll_no, course):
        super().__init__(name,age)

        self.rool_no = roll_no
        self.course = course
        self.__marks = 0

    def set_marks(self,marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("invalid maarks")

    def get_marks(self):
        return self.__marks

    def show_details(self):
        print("Student details")
        print("--------------------")
        super().show_details()
        print("rolll number:", self.roll_no)
        print("course:", self.course)
        print("collage:", self.school_name)
        print("marks:", self.__marks)


    def calculate_grade(self):

        if self.__marks >= 90:
            return "A+"
        elif self.__marks >= 75:
            return"A"
        elif self.__marks >= 60:
            return "B"
        elif self.__marks > 40:
            return "C"
        else:
            return "Fail"


    @classmethod
    def Welcome():
        print("Welcome to student management system!")



class Result(ABC):

    @abstractmethod
    def calculate_result(self):
        pass



class FinalResult(Result):

    def __init__(self, student):
        self.student = student

    def calculate_result(self):
        print("Final grade:", 
              self.student.calculate_grade())




class Techer(Person):
    def __init__(self, name, age,subject):
        super().__init__(name,age)
        self.subject = subject

    def show_details(self):
        print("Techer details")
        print("-------------------------")
        super().show_details()
        print("subject:", self.subject)





def main():

    print("===================================")
    print(" STUDENT MANAGMENT SYSTEM    ")
    print("===================================")

    try:
        name = input("Enter student name:  ")
        age = int(input("Enter age:  "))
        roll = int(input("Enter roll number:  "))
        course = input("Enter  course:  ")


        student = student(
            name, age, roll, course
        )

        marks = float(input("Enter marks:  "))
        student.set_marks(marks)
        student.welcome()
        student.show_details()

        print("grade:", student.calculate_grade())

        result = FinalResult(student)
        result.calculate_result()

        print("--------------------------------")
        techer = Techer(
            "rahul sharma", 35, "python"
        )

        techer.show_details()
        print("program complate successfully!")

    except ValueError:
        print("please enter valid input!")
    except Exception as e:
        print("Error:", e)



if __name__ == "__main__":
    main()

    
        