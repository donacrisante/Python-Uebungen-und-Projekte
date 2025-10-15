from math import pi

def kuppel(höhe:float, radius:float)-> float:
    'Volumen eines halben Rotationsellipsoiden'
    return 2/3 * pi * radius**2 * höhe

def quader(länge:float, breite:float, höhe:float)-> float:
    'Volumen eines Quaders'
    return länge * breite * höhe
    
