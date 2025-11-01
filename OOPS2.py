# Task 1 
# ''' 
# Write a programs to understand class variables and methods 
# ''' 
 
# #solution: 
 
# #Create Class Variables 
# class Student: 
#   # Class variables 
#   school_name = 'ABC School ' 
#   school_id = 1234  
#   def __init__(self, name, roll_no): 
#     self.name = name 
#     self.roll_no = roll_no 
 
# # create first object 
# s1 = Student('Emma', 10) 
# # create second object 
# s2 = Student('Jessa', 20) 
 
 
# #Accessing Class Variables 
# print(s1.name, s1.roll_no, Student.school_name , Student.school_id) 
# print(s2.name, s2.roll_no, Student.school_name,Student.school_id) 
# # access class variable outside class 
# print('Outside class') 
# # access using object reference 
# print(s1.school_name , s1.school_id) 
# # access using class name 
# print(Student.school_name ,  s2.school_id) 
 
# #Modify Class Variables 
# Student.school_name = 'XYZ School' 
# print('After Modification') 
# print(Student.school_name ,  s1.school_name) 
 
 
# Task 2 
 
# ''' 
# Write a programs to understand instance variables and methods 
# ''' 
# #Solution:  
# #Create Instance Variables 
# class Student: 
#     # constructor 
#     def __init__(self, name, age): 
#         # Instance variable 
#         self.name = name 
#         self.age = age 
 
# s1 = Student("Jessa", 20) 
# s2= Student("Kelly", 10) 
 
# # access instance variable 
# print('Object 1') 
# print('Name:', s1.name) 
# print('Age:', s1.age) 
 
# print('Object 2') 
# print('Name:', s2.name) 
# print('Age:', s2.age) 
 
# #Modify Values of Instance Variables 
# stud = Student("Jessa", 20) 
# print('Before') 
# print('Name:', stud.name, 'Age:', stud.age) 
# # modify instance variable 
# stud.name = 'Emma' 
# stud.age = 15 
# print('After') 
# print('Name:', stud.name, 'Age:', stud.age) 
 
 
 
 
 
 
 
 
 
 
# Task 3 
# ''' 
# Write a program to keep record of animal details in a sanctuary/zoo , classify as 
# endangered if population less than 10  
# ''' 
# #Solution:  
# class animals: 
#   sanct_name  = 'Wildy Sanctuary' 
#   sanct_area = '15 square kms' 
#   def __init__(self , name , type , population ): 
#     self.name = name 
#     self.population = population 
#     self.type = type 
#   def show(self): 
#     print('{} is a {} animal\nThe count of {} in Sanctuary is {} '.format(self.name , 
# self.type , self.name , self.population)) 
#   def endangered(self): 
#     if self.population <= 10 : 
#       print(f'{self.name} is ENDANGERED') 
#     else :  
#       print(f'{self.name} is not ENDANGERED') 
 
# print() 
# print('Name of sanctuary :' , animals.sanct_name ) 
# print('Area of sanctuary :' , animals.sanct_area) 
# print() 
# lion = animals('Lion' , 'Carnivore' , 5) 
# lion.show() 
# lion.endangered() 
# print() 
# deer = animals('Deer' , 'Herbivore' , 25) 
# deer.show() 
# deer.endangered() 
# print() 
# meerkats = animals('Meerkat' , 'Omnivore' , 55) 
# meerkats.show() 
# meerkats.endangered() 
 
 
 
 
 
 
 
 
 
# Ex_2_Turt_Class_&_Instance_variables - Solution 
# Task 4 
# ''' 
# Write a program using class and objects to move a turtle using keyboard keys  
# ''' 
# #Solution:  
import turtle 
 
class move: 
  inst = 'Use Arrow Keys For Movement' 
  def __init__(self , t , col  , siz ): 
    self.t = t 
    self.col = col 
    self.siz = siz 
    self.t.pensize(self.siz) 
    self.t.pencolor(self.col) 
     
  def forw(self): 
    self.t.forward(100) 
  def r(self): 
    self.t.right(10) 
  def l(self): 
    self.t.left(10) 
  def backw(self): 
    self.t.undo() 
 
win = turtle.Screen() 
win.bgcolor('White') 
win.screensize(400 , 400) 
 
pen = turtle.Turtle() 
pen.penup() 
pen.hideturtle() 
pen.goto(0 , 150) 
pen.write(move.inst , align='center' , font= ('comicsans' , 10)) 
 
turt = turtle.Turtle() 
t = move(turt ,'red' ,3 ) 
 
win.listen() 
win.onkeypress( t.forw,'Up') 
win.onkeypress(t.l ,'Left') 
win.onkeypress(t.r ,'Right') 
win.onkeypress(t.backw,'Down') 
 
turtle.done() 
 
 
# Assignment_Class_&_Instance_variables – Solution 
# Assignment 
# ''' 
# Create a Computation to perform various calculations on integers numbers like : 
# 1.calculate the factorial of an integer 
# 2.calculate the sum of the first n integers 1 + 2 + 3 + .. + n 
# 3.test the integer is even or odd 
# ''' 
# #solution:  
# class calc: 
#   instrucion = 'fact() for calculating factorial \nsum() for calculating sum\ntest() 
# for testing even or odd' 
#   def __init__(self , num ): 
#     self.num = num 
#   def fact(self): 
#     def fact(n): 
#       if n<=1 : 
#         return 1 
#       else : 
#         return n*fact(n-1) 
#     print(f'Factorial of {self.num} is {fact(self.num)}') 
#   def sum(self): 
#     x = 0  
#     for i in range (self.num+1): 
#       x += i  
#     print(f'Sum of first {self.num} integers is {x}') 
#   def test(self): 
#     if self.num %2== 0 : 
#       print(f'{self.num} is Even Number') 
#     else: 
#       print(f'{self.num} is Odd Number') 
 
# print(calc.instrucion) 
# print() 
# a = calc(5) 
# a.fact() 
# a.sum() 
# a.test() 
 
# print() 
# b= calc(10) 
# b.sum() 
# b.test() 
# b.fact() 
 
