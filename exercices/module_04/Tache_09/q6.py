achats = [
    ("Liam", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Speed Zone", "PlayStation", 49.99),
    ("Liam", "Pixel Quest", "Switch", 39.99),
    ("Noah", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Sky Builder", "PC", 29.99),
    ("Olivia", "Speed Zone", "Xbox", 54.99),
    ("Liam", "Sky Builder", "PC", 29.99),
    ("Noah", "Pixel Quest", "Switch", 39.99)
]
#Le liste des liste tm
list_jeux =[]
list_platforme =[]
sommes_achats = 0
for achat in achats:
    print(f"{achat[0]} a acheter {achat[1]} sur {achat[2]} a {achat[3]}$.")
    list_jeux.append(achat[1])
    list_platforme.append(achat[2])
    sommes_achats += achat[3]

#Affiche qui a acheter quoi sur quoi a quelle prix :)
#Aussi creer le liste des jeux et platforme qui va devenir un ensemble et la somme des achats.

ensemble_jeux = set(list_jeux)
ensemble_platforme = set(list_platforme)
print("Les jeux sont :",ensemble_jeux)
print("Les platformes sont :",ensemble_platforme)
print(f"Le montant totale depenser est {sommes_achats}$")
#Affiche beaucoup de chose.

dict_achats = {}
liam_achats = 0
emma_achats = 0
noah_achats = 0
olivia_achats = 0
for achat in achats:
    if achat[0] == "Liam":
        liam_achats += achat[3]
    elif achat[0] == "Emma":
        emma_achats += achat[3]
    elif achat[0] == "Noah":
        noah_achats += achat[3]
    else:
        olivia_achats += achat[3]
dict_achats["Liam"] = liam_achats
dict_achats["Emma"] = emma_achats
dict_achats["Noah"] = noah_achats
dict_achats["Olivia"] = olivia_achats
#Creer le dict d'achat de chaque eleves.
print(dict_achats)

max_achats = max(dict_achats, key=dict_achats.get)
#Trouve qui a depenser le plus
print(f"{max_achats} a depenser le plus d'argent")

gb_vendue = 0
sz_vendue = 0
pq_vendue = 0
sb_vendue = 0
dict_jeux = {}
for achat in achats:
    if achat[1] == "Galaxy Battle":
        gb_vendue += 1
    elif achat[1] == "Speed Zone":
        sz_vendue += 1
    elif achat[1] == "Pixel Quest":
        pq_vendue += 1
    else:
        sb_vendue += 1
dict_jeux["Galaxy Battle"] = gb_vendue
dict_jeux["Speed Zone"] = sz_vendue
dict_jeux["Pixel Quest"] = pq_vendue
dict_jeux["Sky Builder"] = sb_vendue
#Creer le dict pour combien de chaque jeux a ete vendue.
print(dict_jeux)

for achat in achats:
    if achat[2] == "PC":
        print(f"{achat[1]} est vendue dur PC")
#Affiche les jeux vendu sur PC