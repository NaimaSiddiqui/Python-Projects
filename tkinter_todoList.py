import tkinter 
import tkinter.messagebox
import pickle

root=tkinter.Tk()
root.title("To do list")
# root.geometry("400x400")

def add_task():
    task=entry_task.get()
    if task !="":
        listbox_task.insert(tkinter.END,task)
        entry_task.delete(0,tkinter.END)
    else:
        tkinter.messagebox.showwarning(title="Warning!",message="You must enter a task")

def delete_task():
    try:
        task_index=listbox_task.curselection()[0]
        listbox_task.delete(task_index)
    except:
        tkinter.messagebox.showwarning(title="Warning!",message="You must select a task.")


def save_task():
    tasks=listbox_task.get(0,listbox_task.size())
    
    print(tasks)
    pickle.dump(tasks,open("task.dat","wb"))

def load_task():
    try:
        tasks=pickle.load(open("task.dat","rb"))
        listbox_task.delete(0,tkinter.END)
        for task in tasks:
            listbox_task.insert(tkinter.END,task)
    except:
        tkinter.messagebox.showwarning(title="Warning",message="Can't find file task.dat")
# add GUI
frame_tasks=tkinter.Frame(root)
frame_tasks.pack()
listbox_task=tkinter.Listbox(frame_tasks,height=3,width=50)
listbox_task.pack(side=tkinter.LEFT)
scrollbar_task=tkinter.Scrollbar(frame_tasks)
scrollbar_task.pack(side=tkinter.RIGHT,fill=tkinter.Y)

listbox_task.config(yscrollcommand=scrollbar_task.set)
scrollbar_task.config(command=listbox_task.yview)

entry_task=tkinter.Entry(root,width=50)
entry_task.pack()

button_add_task=tkinter.Button(root,text="ADD TASK",width=20,command=add_task)
button_add_task.pack()

button_delete_task=tkinter.Button(root,text="Delete TASK",width=20,command=delete_task)
button_delete_task.pack()

button_load_task=tkinter.Button(root,text="LOAD TASK",width=20,command=load_task)
button_load_task.pack()

button_save_task=tkinter.Button(root,text="SAVE TASK",width=20,command=save_task)
button_save_task.pack()
root.mainloop()














# https://www.google.com/search?sca_esv=e45b8f9268ce1dda&sxsrf=ADLYWIKRdECtTVFmW9MZXfOjZ19sTmTNbA:1734182461009&q=todo+list+using+python&udm=7&fbs=AEQNm0Aa4sjWe7Rqy32pFwRj0UkWwAFG7ranuZ26H8lR7pf_8A-INd5ojJqZL-l5U4A6ut9d55nEcrHDWh7X1JeNwYHTZi_c0U7U7y2Js42XrarlJ-V4IAQB8zuHBw806uDlpnSbNxcZ1hQS4Cr0kdlC3P7cys-goMFIQmBRJBNRonzik9ivId0OyBg8ArbB-Hf1Auqz1hjSeiB4vKxcZlLZ8KnVzs-djg&sa=X&ved=2ahUKEwiFtcGMraeKAxWsTWwGHbnlIGwQtKgLegQIGRAB&biw=1536&bih=695&dpr=1.25#fpstate=ive&vld=cid:0c4c8216,vid:8qUJ9a_3zSQ,st:0