from tkinter import *

def ändere_label_text():
    label.config(text="Button wurde geklickt!")

def aendere_label_farbe(farbe):
    label.config(bg=farbe)

def zeichne_canvas():
    canvas.create_line(10, 10, 200, 50)
    canvas.create_oval(50, 50, 150, 100, fill="yellow")

fenster = Tk()
fenster.titel = ("Mein GUI-Programm")

label = Label(master=fenster, text="Hallo Welt!")
label.pack()

button = Button(master=fenster, text="Klick mich", command=ändere_label_text)
button.pack()

radiobutton_var = StringVar()
radiobutton_var.set("rot")  # Setzt die Standardfarbe auf Rot

radiobutton_rot = Radiobutton(master=fenster, text="Rot", variable=radiobutton_var, value="red", command=lambda: aendere_label_farbe("red"))
radiobutton_rot.pack()

radiobutton_blau = Radiobutton(master=fenster, text="Blau", variable=radiobutton_var, value="blue", command=lambda: aendere_label_farbe("blue"))
radiobutton_blau.pack()

canvas = Canvas(master=fenster, width=200, height=150)
canvas.pack()
zeichne_canvas()

fenster.mainloop()
