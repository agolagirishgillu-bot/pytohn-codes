from tkinter import *
from tkinter import messagebox

root=Tk()
root.title('Cash Tally')
root.geometry('400x400')

lbl=Label(root,text='Click here',bg='blue',fg='black')
lbl.place(x=180,y=20)
lbl2=Label(root,text='Start the calculation',bg='light blue')
lbl2.place(relx=0.5,y=340,anchor=CENTER)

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
    lbl3=Label(text='enter the total amt',bg='light blue')
    entry=Entry(top)

    lbl4=Label(text='Here is the no. of notes',bg='light grey')

    lbl5=Label(text=' 2000 rupees note',bg='light grey')
    lbl6=Label(text='500 rupees note',bg='light grey')
    lbl7=Label(text='100 rupees note',bg='light grey')

    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)

    def calculator():
        global button
        try:
           note_amt=int(entry.get)

           note2000=note_amt//2000
           note_amt%=2000


           note500=note_amt//500
           note_amt%=500

           note100=note_amt//100
           note_amt%=100

           t1.delete(0,END)
           t2.delete(0,END)
           t3.delete(0,END)

           t1.insert(0,str(note2000))
           t1.insert(0,str(note500))
           t1.insert(0,str(note100))

        except ValueError:
            messagebox.showerror('Error','Please enter a valid amt')

        button=Button(top,text='Calculate',command=calculator,fg='red',bg='light blue')


    lbl3.place()
    lbl4.place()
    lbl5.place(x=180,y=200)
    lbl6.place(x=180,y=230)
    lbl7.place(x=180,y=260)
    button.place(x=240,y=120)
    t1.place(x=270,y=200)
    t3.place(x=270,y=230)
    t2.place(x=270,y=260)

    top.mainloop()

root.mainloop()