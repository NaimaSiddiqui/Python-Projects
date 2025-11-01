''' Ex_1_Project_to_build_4 – Solution 
Task 1 
Write a program for creating ATM interface using classes and objects  
''' 
#Solution: 
# import random 
# import sys 
  
# class ATM(): 
#     def __init__(self, name, account_number, balance = 0): 
#         self.name = name 
#         self.account_number = account_number 
#         self.balance = balance 
          
#     def account_detail(self): 
#         print("\n----------ACCOUNT DETAIL----------") 
#         print(f"Account Holder: {self.name.upper()}") 
#         print(f"Account Number: {self.account_number}") 
#         print(f"Available balance: $ {self.balance}\n") 
          
#     def deposit(self, amount): 
#         self.amount = amount 
#         self.balance = self.balance + self.amount 
#         print("Current account balance:$", self.balance) 
#         print() 
  
#     def withdraw(self, amount): 
#         self.amount = amount 
#         if self.amount > self.balance: 
#             print("Insufficient fund!") 
#             print(f"Your balance is${self.balance} only.") 
#             print("Try with lesser amount than balance.") 
#             print() 
#         else: 
#             self.balance = self.balance - self.amount 
#             print(f"Nu.{amount} withdrawal successful!") 
#             print("Current account balance: $", self.balance) 
#             print() 
  
#     def check_balance(self): 
#         print("Available balance: $", self.balance) 
#         print() 
  
#     def transaction(self): 

#         print(""" TRANSACTION  
#                 ********************* 
#                     Menu: 
#                     1. Account Detail 
#                     2. Check Balance 
#                     3. Deposit 
#                     4. Withdraw 
#                     5. Exit 
#                 ********************* 
#                 """) 
                
#         while True: 
#                     try: 
#                         option = int(input("Enter 1, 2, 3, 4 or 5:")) 
#                     except: 
#                         print("Error: Enter 1, 2, 3, 4, or 5 only!\n") 
#                         continue 
#                     else: 
#                         if option == 1: 
#                             atm.account_detail() 
#                         elif option == 2: 
#                             atm.check_balance() 
#                         elif option == 3: 
#                             amount = int(input("How much you want to deposit($):")) 
#                             atm.deposit(amount) 
#                         elif option == 4: 
#                             amount = int(input("How much you want to withdraw($):")) 
#                             atm.withdraw(amount) 
#                         elif option == 5: 
#                             print(f""" 
#                         printing receipt.............. 
#                 ****************************************** 
#                     Transaction is now complete.                          
#                     Transaction number: {random.randint(10000, 1000000)}  
#                     Account holder: {self.name.upper()}                   
#                     Account number: {self.account_number}                 
#                     Available balance: $.{self.balance}                     
        
#                     Thanks for choosing us as your bank                   
#                 ****************************************** 
#                 """) 
#         sys.exit() 
        
 
 
 
 
# # WELCOME TO BANK 
# ("----------ACCOUNT CREATION----------") 
# name = input("Enter your name: ") 
# account_number = input("Enter your account number: ") 
# print("Congratulations! Account created successfully......\n") 
  
# atm = ATM(name, account_number) 
  
# while True: 
#     trans = input("Do you want to do any transaction?(y/n):") 
#     if trans == "y": 
#         atm.transaction() 
#     elif trans == "n": 
#         print(""" 
#     ------------------------------------- 
#    | Thanks for choosing us as your bank | 
#    | Visit us again!                     | 
#     ------------------------------------- 
#         """) 
#         break 
#     else: 
#         print("Wrong command!  Enter 'y' for yes and 'n' for NO.\n") 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
# Ex_2_Turt_Project_to_build_4 – Solution 
# Task 2 
# ''' 
# Write a program to draw a fully functional analog Clock in python turtle  
# ''' 
 
# #Solution: 
import turtle 
import math 
import datetime 
import pytz 
   
 
screen = turtle.Screen() 
screen.title('Continuous Clock') 
screen.bgcolor('sky blue') 
screen.setup(400,400) 
screen.setworldcoordinates(-400,-400,400,400) 
screen.tracer(0,0) 
 
 
class clock: 
    def __init__(self,hour,minute,second): 
        self.hour, self.minute, self.second = hour, minute, second 
        self.microsecond = 0 
        self.face = turtle.Turtle() 
        self.hand = turtle.Turtle() 
        self.face.hideturtle() 
        self.hand.hideturtle() 
 
    def draw(self): 
        self.draw_face() 
        self.draw_hand() 
         
    def draw_face(self): 
        self.face.clear() 
        self.face.up() 
        self.face.goto(0,-200) 
        self.face.pensize(4) 
        self.face.down() 
        self.face.fillcolor('white') 
        self.face.begin_fill() 
        self.face.circle(200,steps=100) 
        self.face.end_fill() 
        self.face.up() 
        self.face.goto(0,0) 
        self.face.dot(10) 
        self.face.pensize(2) 
        for angle in range(0,360,6): 
            self.face.up() 
            self.face.goto(0,0) 
            self.face.seth(90-angle) 

            self.face.fd(190) 
            self.face.down() 
            self.face.fd(10) 
             
        self.face.pensize(3) 
        for angle in range(0,360,30): 
            self.face.up() 
            self.face.goto(0,0) 
            self.face.seth(90-angle) 
            self.face.fd(180) 
            self.face.down() 
            self.face.fd(20) 
             
        self.face.pensize(4) 
        for angle in range(0,360,90): 
            self.face.up() 
            self.face.goto(0,0) 
            self.face.seth(90-angle) 
            self.face.fd(160) 
            self.face.down() 
            self.face.fd(40) 
         
    def draw_hand(self):     
        self.hand.clear()        
        self.hand.up() 
        self.hand.goto(0,0) 
        self.hand.seth(90-math.floor(((self.hour%12)*60*60*1000000+self.minute*60*1000000+self.second*1000000+self.microsecond)/3600000000*30)) 
        self.hand.down() 
        self.hand.color('black') 
        self.hand.pensize(6) 
        self.hand.fd(100) 
 
        self.hand.up() 
        self.hand.goto(0,0) 
        self.hand.seth(90-
math.floor((self.minute*60*1000000+self.second*1000000+self.microsecond)/60000000*
6)) 
        self.hand.down() 
        self.hand.color('black') 
        self.hand.pensize(4) 
        self.hand.fd(180) 
 
        self.hand.up() 
        self.hand.color('red') 
        self.hand.goto(0,0) 
        self.hand.dot(5) 
        self.hand.seth(90-(self.second*1000000+self.microsecond)/1000000*6) 
        self.hand.down() 
        self.hand.pensize(2) 
        self.hand.fd(190)
 
 
 
def animate(): 
    global c 
    IST = pytz.timezone('Asia/Kolkata') 
    d = datetime.datetime.now(IST) 
    c.hour, c.minute, c.second, c.microsecond = d.hour, d.minute, d.second, d.microsecond 
    c.draw_hand() 
    screen.update() 
    screen.ontimer(animate,100) 
 
 
IST = pytz.timezone('Asia/Kolkata') 
d = datetime.datetime.now(IST) 
c = clock(d.hour,d.minute,d.second) 
c.draw_face() 
screen.update() 
animate() 
turtle.done()
 
 
 
