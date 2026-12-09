from tkinter import *
from tkinter import messagebox

root=Tk()
root.geometry('300x300')
root.title('Virus Scanning')

def scanning():
    a=messagebox.showwarning(random.choice['Alert Virus was detected!',a1])
    print(a)
    

button=Button(root,text='Scan for Virus',command=scanning)
button.pack()

root.mainloop()