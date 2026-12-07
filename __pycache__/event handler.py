from tkinter import *

root=Tk()
root.geometry('100x100')
root.title('Event Handler')

def click(event):
    '''print the charecter associated with the key pressed'''
    print(event.char)

root.bind('<Key>',click)

def show_msg(event):
    print('The Button was clicked.')
    print(event.char)

button=Button(text='Click me')
button.pack()

button.bind('<Button-1>',show_msg)

root.mainloop()