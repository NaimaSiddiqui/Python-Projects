from tkinter import *
import tkinter.messagebox

import time
mw=Tk()

mw.geometry("300x260")
mw.title("Calculator")
text=StringVar()
expression=""
f=("Courier",15,"bold")
mw_text=Entry(mw,font=f,textvariable=text,width=15,bd=2,bg="Powder Blue")
mw_text.pack()

def clickbut(value):
    global expression
    expression=expression+str(value)
    text.set(expression)

def clrbut():
    global expression
    expression=""
    text.set(expression)

def calculate():
    global expression
    try:
        result=eval(str(expression))
        text.set(result)
        expression=str(result)
    except:
        expression="Erro"
        tkinter.messagebox.showwarning(title="Warning!",message="ERROR")
        expression=str(0)


but1=Button(mw,padx=5,pady=5,bd=5,bg="green",command=lambda: clickbut(1),text="1",font=f)
but1.place(x=5,y=50)

but2=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut(2),text="2",font=f)
but2.place(x=50,y=50)

but3=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut(3),text="3",font=f)
but3.place(x=100,y=50)

but4=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut(4),text="4",font=f)
but4.place(x=5,y=100)

but5=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut(5),text="5",font=f)
but5.place(x=50,y=100)

but6=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut(6),text="6",font=f)
but6.place(x=100,y=100)

but7=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut(7),text="7",font=f)
but7.place(x=5,y=150)

but8=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut(8),text="8",font=f)
but8.place(x=50,y=150)

but9=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut(9),text="9",font=f)
but9.place(x=100,y=150)

but0=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut(0),text="0",font=f)
but0.place(x=5,y=200)


butdot=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut("."),text=".",font=f)
butdot.place(x=5,y=200)

butadd=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut("+"),text="+",font=f)
butadd.place(x=150,y=50)


butsub=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut("-"),text="-",font=f)
butsub.place(x=150,y=100)


butmul=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut("*"),text="*",font=f)
butmul.place(x=150,y=150)


butdiv=Button(mw,padx=5,pady=5,bd=5,bg="white",command=lambda: clickbut("/"),text="/",font=f)
butdiv.place(x=150,y=200)


butclr=Button(mw,padx=25,pady=25,bd=5,bg="white",command=clrbut,text="CL",font=f)
butclr.place(x=200,y=50)

buteq=Button(mw,padx=30,pady=30,bd=5,bg="white",command=calculate,text="=",font=f)
buteq.place(x=200,y=150)


mw.mainloop()
