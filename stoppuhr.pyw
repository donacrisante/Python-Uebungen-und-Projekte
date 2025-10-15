from tkinter import *
from time import sleep, time
from _thread import start_new_thread

def run():
    while go:
        zeit = round(time()- startzeit, 3)
        label.config(text=str(zeit)+' Sekunden')
        sleep(0.001)

def start():
    global startzeit, go
    startzeit = time()
    go = True
    start_new_thread(run, ())
    
def stopp():
    global go
    go = False

def reset():
    label.config(text='0.000 Sekunden')

# Widgets
fenster = Tk()
label = Label(master=fenster, font=('Arial',20), fg='white', bg='blue', text='0.000 Sekunden', width=16, height=2)
start_button = Button(master=fenster, text='Start', command=start)
stop_button = Button(master=fenster, text='Stopp', command=stopp)
reset_button = Button(master=fenster, text='Reset', command=reset)

# Layout
label.pack()
start_button.pack(side=LEFT, anchor=W)
stop_button.pack(side=LEFT, anchor=W)
reset_button.pack(side=LEFT, anchor=W)
fenster.mainloop()
