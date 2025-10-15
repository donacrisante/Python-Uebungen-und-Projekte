from tkinter import Tk, Label, Button, Entry, Radiobutton, Text, StringVar, END
from datetime import datetime

def aktuelle_zeit_als_string():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def begruessung():
    name = name_entry.get()
    zeit = zeit_var.get()
    begruessungstext = f"{zeit}, {name}!"
    begruessungslabel.config(text=begruessungstext)
    log.insert(END, f"{aktuelle_zeit_als_string()}: {begruessungstext}\n")

app = Tk()
app.title("Begrüßungs-App")

name_entry = Entry(app)
name_entry.grid(row=0, column=1, padx=10, pady=10)

begruessungslabel = Label(app, text="", font=('Arial', 16))
begruessungslabel.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

begrussungsbutton = Button(app, text="Begrüßen", command=begruessung)
begrussungsbutton.grid(row=0, column=2, padx=10, pady=10)

zeit_var = StringVar()
zeit_var.set("Guten Tag")

Radiobutton(app, text="Guten Morgen", variable=zeit_var, value="Guten Morgen").grid(row=2, column=0)
Radiobutton(app, text="Guten Tag", variable=zeit_var, value="Guten Tag").grid(row=2, column=1)
Radiobutton(app, text="Guten Abend", variable=zeit_var, value="Guten Abend").grid(row=2, column=2)

log = Text(app, height=10, width=50)
log.grid(row=3, column=0, columnspan=3, padx=10, pady=10)

app.mainloop()
