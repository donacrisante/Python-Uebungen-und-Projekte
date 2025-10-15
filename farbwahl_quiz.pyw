from tkinter import *

# Standardfarbe des Fensters
STANDARD_FARBE = "#f0f0f0"

def farbe_aendern():
    wahl = farbwahl.get()
    if wahl == 'A':
        fenster.config(bg='red')
    elif wahl == 'B':
        fenster.config(bg='green')
    elif wahl == 'C':
        fenster.config(bg='blue')

def zuruecksetzen():
    fenster.config(bg=STANDARD_FARBE)
    farbwahl.set(None)

fenster = Tk()
fenster.title("Farbwahl Quiz")

farbwahl = StringVar(value=None)

rb_rot = Radiobutton(fenster, text="Rot", variable=farbwahl, value='A')
rb_gruen = Radiobutton(fenster, text="Grün", variable=farbwahl, value='B')
rb_blau = Radiobutton(fenster, text="Blau", variable=farbwahl, value='C')
btn_bestätigen = Button(fenster, text="Bestätigen", command=farbe_aendern)
btn_zuruecksetzen = Button(fenster, text="Zurücksetzen", command=zuruecksetzen)

rb_rot.grid(row=0, column=0)
rb_gruen.grid(row=1, column=0)
rb_blau.grid(row=2, column=0)
btn_bestätigen.grid(row=3, column=0)
btn_zuruecksetzen.grid(row=3, column=1)

fenster.mainloop()
