import turtle 
from tkinter import *  
from tkinter.messagebox import * 
from tkinter.scrolledtext import ScrolledText 
 
 
root = Tk() 
root.config(bg='Light Green') 
root.geometry('600x600') 
 
 
f = ('Courier' , 10 ) 
data = {} 
 
def show_calc_win(): 
  root.withdraw() 
  calc_win.deiconify() 
 
def b1(): 
  calc_win.withdraw() 
  root.deiconify() 
 
def b2(): 
    root.deiconify() 
    vw.withdraw() 
 
def con1(): 
  c1.deiconify() 
  vw.withdraw() 
  calc_win.withdraw() 
 
def con2(): 
  c2.deiconify() 
  vw.withdraw() 
  calc_win.withdraw() 
 
def feet_to_meters(): 
  try : 
    f = int(ef.get()) 
    i = int(ie.get()) 
    m = round((f*0.305) + (i*0.0254) , 3) 
  except Exception as e : 
    showerror('Error' , 'Fields must contain only numbers' ) 
  else : 
    enth.delete(0,END) 
    enth.insert(0, m ) 
    calc_win.deiconify() 
    c1.withdraw() 
 
def pound_to_kg(): 
  try : 
    weight = int(w.get()) 
    m =round( weight/2.205 , 3) 
  except Exception as e : 
    showerror('Error' , 'Field must contain only numbers' ) 
  else : 
        entw.delete(0,END) 
        entw.insert(0, m ) 
        calc_win.deiconify()  
        c2.withdraw() 
 
def show(): 
  try : 
    height = float(enth.get()) 
    weight = float(entw.get()) 
    age = int(entage.get()) 
    name = entname.get() 
  except Exception as e :  
    showerror('error' , 'Name needs alphabetical data and other feilds need numerical data ') 
  else : 
    entw.delete(0,END) 
    entname.delete(0,END) 
    entage.delete(0,END) 
    enth.delete(0,END) 
    bmi = weight / height**2 
    bfi = (0.23*age)+(1.20*bmi)-16.2 
    l = [name , age , bmi  , bfi] 
    global data 
    data[f'{name}'] = l 
    angle = (bfi*360)/100 
    turtle.TurtleScreen._RUNNING=True 
    win = turtle.Screen() 
    t = turtle.Turtle() 
    t.hideturtle() 
    t.speed(0) 
 
 
 
 

    t.pensize(4) 
    t.pencolor('Black') 
    t.penup() 
    t.goto(0 ,-100) 
    t.pendown() 
    t.begin_fill() 
    t.fillcolor('Lime') 
    t.circle(100) 
    t.end_fill() 
    t.up() 
    t.goto(0 , 0 ) 
    t.left(90) 
    t.begin_fill() 
    t.fillcolor('Red') 
    t.down() 
    t.forward(100) 
    t.backward(100) 
    t.right(angle) 
    t.forward(100) 
    t.left(90) 
    t.circle(100 , angle) 
    t.end_fill() 
    p = turtle.Turtle() 
    p.speed(0) 
    p.hideturtle() 
    p.up() 
    p.goto(0, 115) 
    p.write(f'Hi {name},\nYour BMI is {round(bmi , 2)}' , align = 
'center' , font = ('comicsans' , 15)) 
    p.goto(0, -125) 
    p.pencolor('Lime') 
 
  
 

    p.write(f'Your Lean Body Mass is {round(100-bfi, 2)}%' , align = 
'center' , font = ('comicsans' , 15)) 
    p.goto(0 , -145) 
    p.pencolor('Red') 
    p.write(f'Your Body fat is {round(bfi, 2)}%' , align = 'center' , 
font = ('comicsans' , 15)) 
    win.exitonclick() 
 
 
def view_window(): 
  vw_data.delete( 1.0,END) 
  vw.deiconify() 
  calc_win.withdraw() 
  c1.withdraw() 
  c2.withdraw() 
  root.withdraw() 
  info = '' 
  global data 
  for i in data.keys(): 
    x = data[i] 
    str = f'Name :{x[0]}\nAge :{x[1]}\nBMI :{x[2]}\nBody Fat :{x[3]}%\n\n\n' 
    info = info +str 
  vw_data.insert(INSERT, info)
  heading = Label(root , text='BMI tracker' ,font = ('Comicsans' , 20 , 'bold') ) 
  heading.pack(pady=10) 
 
calc = Button(root , text = 'Calculate BMI' , font = f , command = 
show_calc_win ) 
calc.pack(pady=15) 
 
view= Button(root , text = 'View History ' , font = f , command = 
view_window) 
view.pack(pady = 5) 
 
 
calc_win = Toplevel(root) 
calc_win.config(bg='Light Green') 
calc_win.geometry('600x600') 
 
labname = Label(calc_win , text = 'Enter Name' , font = f) 
labname.pack(pady= 5 ) 
entname = Entry(calc_win , font = f) 
entname.pack() 
 
labage = Label(calc_win , text = 'Enter Age' , font = f) 
labage.pack(pady = 5 ) 
 
 
 
 
 
 
 
  
 

entage = Entry(calc_win , font = f) 
entage.pack() 
 
labh = Label(calc_win , text = 'Enter Height in meters' , font = f) 
labh.pack(pady = 5 ) 
enth = Entry(calc_win , font = f) 
enth.pack() 
 
labw = Label(calc_win , text = 'Enter Weight in Kgs' , font = f) 
labw.pack(pady = 5 ) 
entw = Entry(calc_win , font = f) 
entw.pack() 
 
convert1 = Button(calc_win , text ='Convert Feet \nto Meters' , font = 
('Courier' , 8)  , command = con1 ) 
convert1.place(x = 400 , y = 130) 
 
c1 = Toplevel(root) 
c1.config(bg='Skyblue') 
c1.geometry('200x200') 
 
f = Label(c1 , text='Enter Feet '  ) 
f.pack() 
ef = Entry(c1) 
ef.pack() 
 
i = Label(c1 , text = 'Enter inches ') 
i.pack() 
ie = Entry(c1) 
ie.pack() 
 
  
 

b = Button(c1 , text = 'Convert ' , command = feet_to_meters ) 
b.pack(pady= 5) 
 
 
convert2 = Button(calc_win , text ='Convert Pounds \nto Meters' , font = 
('Courier' , 8) , command=con2 ) 
convert2.place(x = 400 , y = 180) 
 
c2 = Toplevel(root) 
c2.config(bg='Skyblue') 
c2.geometry('200x200') 
 
w = Label(c2 , text='Enter weight\n in pounds'  ) 
w.pack() 
w = Entry(c2) 
w.pack() 
 
wb = Button(c2 , text = 'Convert ' , command = pound_to_kg ) 
wb.pack(pady= 5) 
 
 
 
sb = Button(calc_win , text = 'Show Charts' , font = f , command = show) 
sb.pack(pady=5) 
 
 
back1 = Button(calc_win , text = 'Back' , font = f , command = b1) 
back1.pack(pady = 5) 
 
 
vw = Toplevel(root) 
 
  
 

vw.config(bg='Lightgreen') 
vw.geometry('600x600') 
 
vw_data = ScrolledText(vw , width = 30 , height = 15 , font = f) 
vw_data.pack(pady = 5) 
back2 = Button(vw , text = 'Back' , font = f , command = b2) 
back2.pack(pady = 5) 
 
root.mainloop() 