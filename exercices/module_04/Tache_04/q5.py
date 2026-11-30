grille = [[1,2,3],[4,5,6],[7,8,9]]

l_1 = grille[0]
l_2 = grille[1]
l_3 = grille[2]

sommes_1 = 0
sommes_2 = 0
sommes_3 = 0

for valeurs in l_1:
    sommes_1 += valeurs
for valeurs in l_2:
    sommes_2 += valeurs
for valeurs in l_3:
    sommes_3 += valeurs

liste_finales =[]
liste_finales.append(sommes_1)
liste_finales.append(sommes_2)
liste_finales.append(sommes_3)

print(f"listes finales {liste_finales}")