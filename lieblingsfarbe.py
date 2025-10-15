from tkinter import *

farben_dict = {
    "Rot": "red",
    "Grün": "green",
    "Blau": "blue"
}

def farbe_anzeigen():
    ausgewaehlte_farbe = farbwahl.get()
    farbanzeige_label.config(text=f"Du hast {ausgewaehlte_farbe} gewählt")
    canvas.config(bg=farben_dict[ausgewaehlte_farbe])

fenster = Tk()
fenster.title("Farbwahl")

# e) Kontrollvariable für Radiobuttons
farbwahl = StringVar()
farbwahl.set("Rot")  # Standardauswahl

# Widgets
# a) Label anzeigen
label = Label(fenster, text="Wähle deine Lieblingsfarbe:")
label.grid(row=0, column=0, columnspan=2)

# b) Radiobuttons
rot_rb = Radiobutton(fenster, text="Rot", variable=farbwahl, value="Rot")
rot_rb.grid(row=1, column=0)

gruen_rb = Radiobutton(fenster, text="Grün", variable=farbwahl, value="Grün")
gruen_rb.grid(row=1, column=1)

blau_rb = Radiobutton(fenster, text="Blau", variable=farbwahl, value="Blau")
blau_rb.grid(row=1, column=2)

# c) Bestätigungsbutton
bestaetigen_button = Button(fenster, text="Bestätigen", command=farbe_anzeigen)
bestaetigen_button.grid(row=2, column=0, columnspan=3)

# c) Label für Ergebnis
farbanzeige_label = Label(fenster, text="Ausgewählte Farbe: Rot")
farbanzeige_label.grid(row=3, column=0, columnspan=3)

# d) Canvas zum Farbwechsel
canvas = Canvas(fenster, width=200, height=100, bg="red")
canvas.grid(row=4, column=0, columnspan=3)

fenster.mainloop()
