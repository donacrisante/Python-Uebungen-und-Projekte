from PIL import Image

# Schwellwert definieren
threshold = 200

# Bild laden (achte darauf, dass der Pfad stimmt)
image = Image.open("mars.jpg")
image = image.convert("RGB")  # Falls das Bild keinen RGB-Modus hat

# Neue Bilddaten generieren
new_pixels = []

for pixel in image.getdata():
    r, g, b = pixel
    if r > threshold:
        r = min(255, r * 2)  # Rot verdoppeln, max. 255
        new_pixels.append((r, g, b))
    else:
        g = min(255, g * 2)  # Grün verdoppeln
        b = min(255, b * 2)  # Blau verdoppeln
        new_pixels.append((r, g, b))

# Neues Bild erzeugen
new_image = Image.new("RGB", image.size)
new_image.putdata(new_pixels)

# Bild anzeigen
new_image.show()

# Optional: Falschfarbenbild speichern
new_image.save("mars_falschfarben.jpg")
