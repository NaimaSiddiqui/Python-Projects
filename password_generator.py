from tkinter import *
from tkinter.messagebox import *
import random

root=Tk()
root.config(bg="violet")
root.geometry("400x500")
root.title("Password Generator")

def show():
    password=""
    str="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    strlow=str.lower()
    print(strlow)
    len=ent1.get()
    num="0987654321"
    spe="!@#$%"
    if len.isdigit()==False:
        showerror("Error","length must be an integer")
        ent1.delete(0,END)
    else:
        res=radio.get()
        print(res)
        if res==0:
            showerror("Error","Select one option")
        elif res==1:
            print(len,type(len))
            for i in range(int(len)):
                letter=random.choice(str+strlow)
                password=password+letter
                label.config(text=password)
        elif res==2:
            print(len,type(len))
            for i in range(int(len)):
                letter=random.choice(str+strlow+num)
                password=password+letter
                label.config(text=password)
        elif res==3:
            print(len,type(len))
            for i in range(int(len)):
                letter=random.choice(str+strlow+spe)
                password=password+letter
                label.config(text=password)

            
 





f=("Cosmicsans",10)
lab1=Label(root,text="Enter the length of ur password:",font=f)
lab1.pack(pady=5)
ent1=Entry(root,font=f)
ent1.pack(pady=5)
radio=IntVar()
R1=Radiobutton(root,text="Include only letter",font=f,variable=radio,value=1)
R1.pack(pady=5)
R2=Radiobutton(root,text="Include letters and numbers",font=f,variable=radio,value=2)
R2.pack(pady=5)
R3=Radiobutton(root,text="Include special character letters and numbers",font=f,variable=radio,value=3)
R3.pack(pady=5)
show=Button(root,text="Generate Password",font=f,command=show)
show.pack(pady=5)

g=("Courier",15)
label=Label(root,font=g)
label.pack(pady=10)



root.mainloop()