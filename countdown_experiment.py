from time import sleep
from tkinter import *
from _thread import start_new_thread

def countdown():
    start_new_thread(zählen, ())

def zählen():
    for zahl in ['1', '2', '3', 'Los!']:
        label.config(text=zahl)
        sleep(1)
    sleep(2)
    label.config(text='')

fenster = Tk()
label = Label(master=fenster, font=('Arial', 40), width=6)
button = Button(master=fenster, command=countdown, text=' Start ')

label.pack()
button.pack()
fenster.mainloop()
