from tkinter import *
from tkinter.messagebox import *
mw=Tk()
mw.config(bg="lime")
mw.geometry("400x500")
mw.title("Data Tracker")
data=[]

def add():
    name=ent_name.get()
    age=ent_age.get()
    occ=ent_occ.get()
    if name.isalpha()==False:
        showerror("Error","Name shud be alphabets only")
        ent_name.delete(0,END)
    if age.isdigit()==False:
        showerror("Error","Age shud be number only")
        ent_age.delete(0,END)
    if occ.isalpha()==False:
        showerror("Error","Occupation shud be alphabets only")
        ent_occ.delete(0,END)
    else:
        str=f"Name:{name} Age:{age} Occupation:{occ} \n"
        data.append(str)
        print(data)
        showinfo("Success","Record added")
        ent_name.delete(0,END)
        ent_age.delete(0,END)
        ent_occ.delete(0,END)


def view():
    list_box.delete(0,END)
    mw.withdraw()
    vw.deiconify()
    for i in data:
        list_box.insert(END,i)

def remove():
    item=list_box.get(list_box.curselection())
    data.remove(item)
    list_box.delete(ANCHOR)
    showinfo("Success","Record Removed")


def back():
    vw.withdraw()
    mw.deiconify()

f=("Courier",10)
label1=Label(mw,text="Enter Name",font=f)
label1.pack()
ent_name=Entry(mw,font=f,bd=2)
ent_name.pack(pady=3)

label2=Label(mw,text="Enter Age",font=f)
label2.pack()
ent_age=Entry(mw,font=f,bd=2)
ent_age.pack(pady=3)

label3=Label(mw,text="Enter Occuputation",font=f)
label3.pack()
ent_occ=Entry(mw,font=f,bd=2)
ent_occ.pack(pady=3)

add_but=Button(mw,text="Add",font=f,command=add)
add_but.pack(pady=5)

view_but=Button(mw,text="View",font=f,command=view)
view_but.pack(pady=5)

vw=Toplevel()
vw.geometry("400x500")
vw.config(bg="pink")
vw.title("View Box")
list_box=Listbox(vw,width=60,height=10,font=f)
list_box.pack(pady=5)
sb=Scrollbar(vw)
sb.pack(side=RIGHT)
list_box.config(yscrollcommand=sb.set)
sb.config(command=list_box.yview)
rem_button=Button(vw,text="Remove",font=f,command=remove)
rem_button.pack(pady=5)
back_button=Button(vw,text="Back",font=f,command=back)
back_button.pack(pady=5)

mw.mainloop()