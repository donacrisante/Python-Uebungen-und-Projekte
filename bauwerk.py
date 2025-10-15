from volumen import *
summe = 0
eingabe = input('(Q)uader, (K)uppel, (E)nde: ')
wihle eingabe in 'kKqQ':
    if eingabe in 'kK':
        h = float(input('Höhe (m): '))
        r = float(input('Radius (m): '))
        n = int(input('Anzahl dieser Kuppeln: '))
        summe += n * kuppel(h, r)
    elif eingabe in 'qQ':
        l = float(input('Länge (m): '))
        b = float(input('Breite (m): '))
        h = float(input('Höhe (m): '))
        n = int(input('Anzahl dieser Quader: '))
        summe += n* quader(l, b, h)
    eingabe = input('(Q)uader, (K)uppel, (E)nde: ')
print(('Das Volumen des Gebäudes ist ',
       round(sume, 2), 'm²')
