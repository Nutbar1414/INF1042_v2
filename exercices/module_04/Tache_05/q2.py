notes =(89, 24, 64, 77, 85, 75, 19, 73, 90, 99, 88, 83)
sommes = 0

for valeurs in notes:
    sommes += valeurs

moyenne = round(sommes/len(notes), 2)

print(f"le moyen de la notes est {moyenne}")