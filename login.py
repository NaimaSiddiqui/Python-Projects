# word=input("Enter the word:")


# lc={}
# for w in word:
#     co=lc.get(w)
#     if co is None:
#         lc[w]=1
#     else:
#         lc[w]=co+1

# print(lc)



from tkinter import *
from tkinter.messagebox import *

data={}



def sign1():
    nw.deiconify()
    root.withdraw()
    print(data)

def sign2():
    usr=ent_usr1.get()
    pw1=ent_pass2.get()
    pw2=ent_pass3.get()

    if usr=="" or pw1=="" or pw2=="":
        showerror("Error","Fields cannot be blank")
    elif usr in data.keys():
        showerror("Error","Username already exist")
        usr=ent_usr1.delete(0,END)
        pw1=ent_pass2.delete(0,END)
        pw2=ent_pass3.delete(0,END)
    else:
        if pw1==pw2:
            showinfo("Success","New user created")
            data[usr]=pw1
            usr=ent_usr1.delete(0,END)
            pw1=ent_pass2.delete(0,END)
            pw2=ent_pass3.delete(0,END)
        else:
            showerror("Error","Passwords donot match")
            pw1=ent_pass2.delete(0,END)
            pw2=ent_pass3.delete(0,END)
    print(data)




def back():
    root.deiconify()
    nw.withdraw()


def back2():
    root.deiconify()
    lw.withdraw()


def log():
    usrname=ent_usr.get()
    pw=ent_pass.get()
    if usrname=="" or pw=="":
      showerror("Error","Fields cannot be blank")
    elif usrname in data.keys():
        x=data[f'{usrname}']
        if x==pw:
            lw.deiconify()
            root.withdraw()
            ent_usr.delete(0,END)
            ent_pass.delete(0,END)
        else:
            showerror("Error","Wrong Password")
            pw=ent_pass.delete(0,END)
    else:
        showerror("Error","Wrong Username")
        ent_usr.delete(0,END)
        ent_pass.delete(0,END)




root=Tk()
root.geometry("400x400")
root.config(bg="powderblue")
lab1=Label(root,text="Enter username")
lab1.pack(pady=10)
ent_usr=Entry(root)
ent_usr.pack(pady=5)

lab2=Label(root,text="Enter password")
lab2.pack()
ent_pass=Entry(root)
ent_pass.pack(pady=5)

login=Button(root,text="Login",command=log)
login.pack()
new_usr=Button(root,text="New user\nSignup here",command=sign1)
new_usr.pack(pady=5)

nw=Toplevel(root)
nw.geometry("400x400")
nw.config(bg="powderblue")
lab3=Label(nw,text="Enter username")
lab3.pack(pady=5)

ent_usr1=Entry(nw)
ent_usr1.pack(pady=5)

lab4=Label(nw,text="Enter Password")
lab4.pack(pady=5)
ent_pass2=Entry(nw,show="*")
ent_pass2.pack(pady=5)
lab5=Label(nw,text="Confirm Password")
lab5.pack(pady=5)
ent_pass3=Entry(nw,show="*")
ent_pass3.pack(pady=5)

signup=Button(nw,text="Signup",command=sign2)
signup.pack(pady=5)
back1=Button(nw,text="Back",command=back)
back1.pack()

lw=Toplevel(root)
lw.geometry("400x400")
lw.config(bg="powderblue")
wel=Label(lw,text="Wlecome !\n Login Successful")
wel.pack(pady=5)
nw.iconify()
lw.iconify()
root.mainloop()



















