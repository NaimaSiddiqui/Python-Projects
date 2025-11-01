from tkinter import *
from tkinter.messagebox import *
mw=Tk()
mw.config(bg="lime")
mw.geometry("400x500")
data=[]

def add():
    pass


f=("Courier",8)
label1=Label(mw,text="Enter Name",font=f)
label1.pack(pady=5)

ent_name=Entry(mw,font=f,bd=2)
ent_name.pack(pady=3)

label2=Label(mw,text="Enter Age",font=f)
label2.pack(pady=5)

ent_age=Entry(mw,font=f,bd=2)
ent_age.pack(pady=3)


label3=Label(mw,text="Enter Ocuupation",font=f)
label3.pack(pady=5)

ent_occ=Entry(mw,font=f,bd=2)
ent_occ.pack(pady=3)

addbut=Button(mw,text="Add",font=f,command=add)
addbut.pack(pady=5)

vbut=Button(mw,text="View",font=f,command=add)
vbut.pack(pady=5)

vw=Toplevel(mw)
vw.geometry("400x500")
vw.config(bg="yellow")

listbox=Listbox(vw,width=60,height=10,font=f)
listbox.pack(pady=5)

sb=Scrollbar(vw)
sb.pack(side=RIGHT)

listbox.config(yscrollcommand=sb.set)
# listbox.config(command=listbox.yview)


mw.mainloop()