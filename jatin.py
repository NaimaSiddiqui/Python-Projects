from tkinter import *
import turtle
from tkinter.messagebox import *
root=Tk()
data={}
root.config(bg="lightgreen")
root.geometry("600x600")
def show_add():
  global data
  print("show_add called")
  record={e1.get():e2.get()}
  data.update(record)
  print("record added")
  print(data, type(record))
  add.deiconify()
  root.withdraw()
def view():
  global data
  root.withdraw()
  vw.deiconify()
  # for key in data.keys():
  #   print(key)

def b1():
  root.deiconify()
  add.withdraw()

def add_percent():
  pass 
add_but=Button(root,text="add record",command=show_add)
add_but.pack(pady=10)
view_but=Button(root,text="view record",command=view)
view_but.pack(pady=10)
chart_but=Button(root,text="show charts")
chart_but.pack(pady=10)







add=Toplevel(root)
add.config(bg="lightgreen")
add.geometry("600x600")
l1=Label(add,text="Enter Name")
l1.pack(pady=10)
e1=Entry(add)
e1.pack(pady=10)
l2=Label(add,text="Enter Marks")
l2.pack(pady=10)
e2=Entry(add)
e2.pack(pady=10)
add_but=Button(add,text="Add Record",command=add_percent)
add_but.pack(pady=10)
b1_but=Button(add,text="Back",command=b1)
b1_but.pack(pady=10)

vw=Toplevel(root)
vw.config(bg="lightgreen")
vw.geometry("600x600")

root.mainloop()









#turtle.done()