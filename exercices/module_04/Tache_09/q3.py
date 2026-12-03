liste_a = ["Batterie","Basse","Piano","Basse","Guitare","Batterie"]
liste_b = ["Piano","Voix","Guitare","Synthe","Piano"]
#Les liste.

set_a = set(liste_a)
set_b = set(liste_b)
#Convertis les liste en ensemble.

print("Element unique des deux liste: :",set_a^set_b)
print("Element qui apparaissent dans les deux listes :",set_a|set_b)
print("Element qui apparaissent dans une seule des deux listes :",set_a-set_b,set_b-set_a)
#wawaweewow