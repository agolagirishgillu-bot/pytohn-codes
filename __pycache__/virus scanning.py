from tkinter import *
from tkinter import messagebox
import random

root=Tk()
root.geometry('300x300')
root.title('Virus Scanning')

def scanning():
    a1=Label(text='Yuor system is safe!',fg='green')
    a=messagebox.showwarning(random.choice['Alert Virus was detected!',a1])
    print(a)
    

button=Button(root,text='Scan for Virus',command=scanning)
button.pack()

root.mainloop()