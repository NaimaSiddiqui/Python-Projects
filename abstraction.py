str_list = "Welcome to Turito" 
age = 50 
pi = 3.14 
c_num = 3j+10 
boo = True 
my_list = ["A", "B", "C", "D"] 
my_tuple = ("A", "B", "C", "D") 
my_dict = {"A":"a", "B":"b", "C":"c", "D":"d"} 
my_set = {'A', 'B', 'C', 'D'} 
 
# print("The type is : ",type(str_list)) 
# print("The type is : ",type(age)) 
# print("The type is : ",type(pi)) 
# print("The type is : ",type(c_num)) 
# print("The type is : ",type(boo)) 
# print("The type is : ",type(my_list)) 
# print("The type is : ",type(my_tuple)) 
# print("The type is : ",type(my_dict)) 
# print("The type is : ",type(my_set)) 
 
class abc : 
  x = '123' 
  y = 123.97 
 

  def __init__(self , a , b): 
    self.a = a  
    self.b = b 
  def add(self): 
    return self.a + self.b 
 
class xyz(abc): 
  pass 
 
check1 = abc(1, 2) 
a1 = check1.add() 
check2 = xyz(1 ,2) 
#TYPE check of class and class variables  
print("39",type(abc)) 
print(type(abc.x)) 
print(type(abc.y)) 
#type check of objects 
print("43",type(check1)) 
print(type(check2)) 
print( a1 , type(a1)) 
print() 
#Example of type() with a name, bases, and dict Parameter  
o1 = type('X', (object,), dict(a='abc', b=12)) 
print(type(o1)) 
print(vars(o1)) 
class test: 
    a = 'Foo' 
b = 12 
o2 = type('Y', (test,), dict(a='acb', b=12)) 
print(type(o2)) 
print(vars(o2)) 