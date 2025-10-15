from tkinter import Tk, Label, Entry, Button

def ok_action():
    print(entry_widget.get())

def cancel_action():
    fenster.destroy()

fenster = Tk()
fenster.title("Mein erstes GUI-Programm")

label_widget = Label(fenster, text="Willkommen zu meinem Programm!", font=('Arial', 14), bg='yellow', fg='blue')
label_widget.grid(row=0, column=0, columnspan=2)

entry_widget = Entry(fenster, width=20)
entry_widget.grid(row=1, column=0, columnspan=2)

ok_button = Button(fenster, text="OK", command=ok_action)
ok_button.grid(row=2, column=0)

cancel_button = Button(fenster, text="Abbrechen", command=cancel_action)
cancel_button.grid(row=2, column=1)

fenster.mainloop()
