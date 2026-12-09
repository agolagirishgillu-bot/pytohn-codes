from tkinter import *
from tkinter.filedialog import askopenfilename , asksaveasfilename

window=Tk()
window.title('Text editor file')
window.geometry('300x300')

window.rowconfigure(0,minsize=800,wieght=1)
window.columnconfigure(1,minsize=800,wieght=1)

def open_file():
    '''Open text editor'''
    filepath=askopenfilename(filetype=[('Text File','.txt','All file','*.*')])
    if not filepath:
        return

    txt_edit.delete(1.0,END)

    with open(filepath('r')) as input_file:

        text=input_file.read()

        txt_edit.insert(END,text)
        input_file.close()

        window.title(f'Text Editing-{filepath}')

def save_file():
    '''Save Edited File.'''
    filepath=asksaveasfilename(defaultextension='txt'(filetype=('Text File','.txt','All file','*.*')))
    if not filepath:
        return

    with open(filepath('r')) as input_file:

        text=txt_edit.get(1.0,END)
        
