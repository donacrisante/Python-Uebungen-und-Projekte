from tkinter import *
D = {'USD': 1.22, 'GBP': 0.91, 'JPY': 126.7}

def berechnen():
    euros = float(eingabe.get())
    ergebnis = euros * D[waehrung.get()]
    ausgabetext = '{} {}'.format(ergebnis, waehrung.get())
    ausgabe.config(text=ausgabetext)

fenster = Tk()
fenster.title('Währungsrehner')
waehrung = StringVar()
usd = Radiobutton(master=fenster, text='Dollar', value='USD', variable=waehrung)
gbp = Radiobutton(master=fenster, text='Britisches Pfund', value='GBP', variable=waehrung)
jpy = Radiobutton(master=fenster, text='Japanischer Yen', value='JPY', variable=waehrung)
ausgabe = Label(master=fenster, bg='blue', fg='white', font=('Arial', 25), width=15)
label= Label(master=fenster, text='Euros: ')
usd.select()
eingabe = Entry(master=fenster)
button = Button(master=fenster, text='Rechnen', command=berechnen)

ausgabe.pack()
usd.pack(anchor=W)
gbp.pack(anchor=W)
jpy.pack(anchor=W)
label.pack(side=LEFT)
eingabe.pack(side=LEFT)
button.pack(side=LEFT)
fenster.mainloop()
