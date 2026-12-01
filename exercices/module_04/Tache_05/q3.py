valeurs =(53, 23, 56, 74, 85, 22, 34)

valeurs_liste = list(valeurs)

valeurs_liste.remove(53)
valeurs_liste.insert(0,"electric boogaloo")

valeurs_tuple = tuple(valeurs_liste)

print(valeurs_tuple)