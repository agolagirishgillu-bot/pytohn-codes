from tkinter import *
from tkinter import messagebox,ttk

root=Tk()
root.geometry('500x500')

class managning():
    def __init__(self,root):
        self.root=root
        self.root.title('Restruatant Managning System')

        self.menu_item={'Fries':2,
                        'Burger':2,
                        'Pizza':2,
                        'Drink':2}

        self.exchange_rate=82
        self.set_up_background(root)

        frame=ttk.Frame(root)
        frame.place(x=0.5,y=0.5,anchor=CENTER)

        tk=Label(frame,text='Restruatant App')
        font=(frame,'Arial',36,'bold').grid(row=0,column=3,padx=10,pady=10)

        self.menu_label={}
        self.menu_quantities={}

        for i,(items,price) in enumerate (self.menu_item(),start=1):
            label=ttk.Label(
                frame,
                text=f'{menu_item} (${price}:'),font=('Arial',12)

            label.grid(row=i,column=0,padx=5,pady=10)

            self.menu_item[items]=label
            quantity_entry=Entry(frame,width=5)
            quantity_entry.grid(row=i,column=1,padx=10,pady=5)

            self.currency_var=tk.Stringvar()
            ttk.Label(frame,text='Currency',font=('Arial',12)).grid
