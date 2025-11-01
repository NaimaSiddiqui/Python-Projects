from tkinter import *
from tkinter.messagebox import *
import time
data={}
root=Tk()

root.geometry("300x260")
root.title("Phonebook")
f=("Courier",15,"bold")
root.config(bg="yellow")

def get():
    nam=ent1.get()
    global p
    if nam=="":
        showerror("erroe","Enter name")
    elif nam in data.keys():
        p=data[f"{nam}"]
        lab.config(text=f"phone no: {p}")
    else:
        showerror("erroe","Name doesn't exist")
        lab.config(text="phone no: ")

def addnew():
    aw.deiconify()
    root.withdraw()
def add():
    name=ent2.get()
    ph=ent3.get()
    if name=="" or ph=="":
        showerror("erroe","Fields cant be empty")
    elif name.isalpha()==False:
        showerror("erroe","Name shud have alphabets")
    elif ph.isdigit()==False:
        showerror("erroe","Phone no shud have digits")
    else:
        data[f"{name}"]=f"{ph}"
        showinfo("Success","Contact Added")
        ent2.delete(0,END)
        ent3.delete(0,END)
        print(data)





def back():
    root.deiconify()
    aw.withdraw()

lab1=Label(root,text="Enter Name")
lab1.pack(pady=5)

ent1=Entry(root)
ent1.pack(pady=5)

but=Button(root,text="Get number",command=get)
but.pack(pady=5)

lab=Label(root)
lab.pack(pady=5)

but1=Button(root,text="Add New",command=addnew)
but1.pack(pady=10)

aw=Toplevel(root)
aw.title("phonebook")
aw.geometry("400x400")
aw.config(bg="lightgreen")

lab2=Label(aw,text="Enter Name")
lab2.pack(pady=5)
ent2=Entry(aw)
ent2.pack(pady=5)
lab3=Label(aw,text="Enter Number")
lab3.pack(pady=5)
ent3=Entry(aw)
ent3.pack(pady=5)
but2=Button(aw,text="ADD",command=add)
but2.pack(pady=10)
bck=Button(aw,text="Back",command=back)
bck.pack(pady=10)

root.mainloop()