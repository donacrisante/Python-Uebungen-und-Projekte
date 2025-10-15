from tkinter import *

fenster = Tk()
canvas = Canvas(master=fenster, width=200, height=200, bg='white')
nr = canvas.create_oval(50, 50, 150, 150, fill='turquoise', outline= '')

canvas.pack()
