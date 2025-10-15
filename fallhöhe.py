def fallhöhe(t, g=9.81):
    s = 0.5 * g * t**2
    return s

while True:
    zeit = float(input('Fallzeit in Sekunden: '))
    beschleunigung = input('g in m/s²: ')
    if beschleunigung:
        höhe = fallhöhe(zeit, float(beschleunigung))
    else:
        höhe = fallhöhe(zeit)
    print('Fallhöhe:' , round(höhe, 2), 'm')


fallhöhe(3)






          
