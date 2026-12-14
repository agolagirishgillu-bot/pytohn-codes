from tkinter import *

root=Tk()
root.title('Main Window')
root.geometry('300x300')
def top_lvl():
    top=Toplevel()
    top.geometry('100x100')
    top.title('Mini Window')

    lbl=Label(top,text='This the top Level Window')
    lbl.pack()

    top.mainloop()

lbl1=Label(root,text='This the Main Window')
buttn=Button(root,text='Click here to open the Top Level Window',command=top_lvl)

lbl1.pack()
buttn.pack()

root.mainloop()