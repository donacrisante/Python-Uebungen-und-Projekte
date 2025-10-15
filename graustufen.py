from tkinter import *

DATEINAME = 'dona_indien.png'
S1, S2 = 255, 510

def bearbeiten():
    for x in range (bild.width()):
        for y in range (bild.height()):
            c = bild.get(x, y)
            helligkeit = sum(c)
            if helligkeit < S1:
                bild.put('black', (x, y))
            elif helligkeit < S2:
                bild.put('grey', (x, y))
            else:
                bild.put('white', (x, y))

fenster = Tk()
bild = PhotoImage(file=DATEINAME)
button = Button(master=fenster, command=bearbeiten, font=('Arial', 14), text='Bearbeiten')
label = Label(master=fenster, image=bild)

label.pack()
button.pack(fill=X)
fenster.mainloop()
                         
