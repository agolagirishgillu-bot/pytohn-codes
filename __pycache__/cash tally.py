from tkinter import *
from tkinter import messagebox

root=Tk()
root.title('Cash Tally')
root.geometry('400x400')

lbl=Label(root,text='Click here',bg='blue',fg='black')
lbl.pack(x=180,y=20)
lbl2=Label(root,text='Start the calculation',bg='light blue')
lbl2.pack(relx=0.5,y=340,anchor=CENTER)

def show_msg():
    a=messagebox.showinfo('Alert','Do u want to start calculate')

    if a=='yes':
        topwin()


bttn=Button(root,text='Click to start',command=show_msg,fg='black',)
bttn.place(x=260,y=360)

def topwin():
    top=Toplevel()
    top.title('Top')
    top.geometry('200x200')
    lbl3=Label(text='entee the total amt',bg='light blue')
    entry=Entry(top)

    lbl4=Label(text='Here is the no. of notes',bg='light grey')

    lbl5=Label(text=' 2000 rupees note',bg='light grey')
    lbl6=Label(text='500 rupees note',bg='light grey')
    lbl7=Label(text='100 rupees note',bg='light grey')

    entry=Entry(top)
    entry=Entry(top)
    entry=Entry(top)

