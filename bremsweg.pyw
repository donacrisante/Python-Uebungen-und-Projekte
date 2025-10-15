from tkinter import *

D = {('asphalt', 'trocken'):8.0,
('asphalt', 'nass'):6.0,
('kopf', 'trocken'):6.0,
('kopf', 'nass'):5.0,}


def berechnen():
    v = float(eingabe.get())
    a = D[(fahrbahn.get(), zustand.get())]
    ergebnis = v**2/(2 * a)
    ergebnis = round(ergebnis, 2)
    ausgabetext = str(ergebnis) + ' m'
    ausgabe.config(text=ausgabetext)

fenster = Tk()
fenster.title('Bremsweg berechnen')
fahrbahn = StringVar()
zustand = StringVar()

rb_asphalt = Radiobutton(master=fenster, text='Asphalt', value='asphalt', variable=fahrbahn)
rb_kopfstein = Radiobutton(master=fenster, text='Kopfsteinpflaster', value= 'kopf', variable=fahrbahn)
rb_trocken = Radiobutton(master=fenster, text='trocken', value='trocken', variable=zustand)
rb_nass = Radiobutton(master=fenster, text='nass', value='nass', variable=zustand)

ausgabe = Label(master=fenster, bg='white', font=('Arial', 25), width=15, text = ' ')
lb_fahrbahn = Label(master=fenster, text='Fahrbahn: ')
lb_zustand = Label(master=fenster, text='Zustand: ')
lb_eingabe = Label(master=fenster, text='Geschwindigkeit (km/h): ')

rb_asphalt.select()
rb_trocken.select()

eingabe = Entry(master=fenster)
button = Button(master=fenster, text='Rechnen', command=berechnen)

ausgabe.pack(pady = 10)
lb_fahrbahn.pack(anchor=W)
rb_asphalt.pack(anchor=W)
rb_kopfstein.pack(anchor=W)
lb_zustand.pack(anchor=W)
rb_trocken.pack(anchor=W)
rb_nass.pack(anchor=W)
lb_eingabe.pack(side=LEFT)
eingabe.pack(side=LEFT)
button.pack(padx=5, pady=5 )

fenster.mainloop()
