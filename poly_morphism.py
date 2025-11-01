class English: 
  def greeting(self): 
    print("Hello") 
class French: 
  def greeting(self): 
    print("Bonjour") 
class Spanish: 
  def greeting(self): 
    print("Hola") 
class Hindi: 
  def greeting(self): 
    print("Namaste") 
class Japanese: 
  def greeting(self): 
    print("Konichiwa") 
class German: 
  def greeting(self): 
    print("Guten Tag") 
       
def intro(language): 
    language.greeting() 
 
e1 = English() 
f1= French() 
g1 = German() 
j1 = Japanese() 
s1 = Spanish() 
h1 = Hindi() 
 
print('Greeting Message in English ')  
intro(e1) 
print('Greeting Message in French ' ) 
intro(f1) 
print('Greeting Message in German ' ) 
intro(g1) 
print('Greeting Message in Spanish '  ) 
intro(s1) 
print('Greeting Message in Japanese '  ) 
intro(j1) 
print('Greeting Message in Hindi '  ) 
intro(h1) 
 
 
 
 
 
 
 
 
 
# # ..................Operator overloading....................
# class book : 
#  def __init__(self , nop ): 
#   self.nop = nop 
#  def __add__(self , other ): 
#   print("__add__ called")
#   res = self.nop +other.nop 
#   return res 
#  def __sub__(self , other ): 
#   res = self.nop - other.nop 
#   return res 
#  def __mul__(self , other ): 
#   res = self.nop*other.nop 
#   return res 
 
 
 
# b1 = book(700) 
# b2 = book(500) 
 
# r1 = b1+b2 
# # print('Sum of pages :' , r1) 
 
# # r2 =b1-b2 
# # print('Diffrence of pages :' , r2) 
 
# # r3 = b1*b2 
# # print('Product of pages :' , r3) 
 