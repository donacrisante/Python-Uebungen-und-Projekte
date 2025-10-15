from tkinter import *

# Funktion, um Farbe zu setzen
def farbe_anzeigen():
    try:
        farb_label.config(bg=farbe_entry.get())
    except TclError:
        farb_label.config(text="Ungültiger Farbcode", bg="white")

# Widgets
fenster = Tk()
fenster.title("Farbmischer")
fenster.geometry("300x200")

farb_label = Label(master=fenster, width=25, height=8)
farbe_entry = Entry(master=fenster, width=8)
button = Button(master=fenster, text="Farbe anzeigen", command=farbe_anzeigen)

# Layout
farb_label.pack()
farbe_entry.pack(side=LEFT)
button.pack(side=LEFT)

# Start der GUI
fenster.mainloop()
