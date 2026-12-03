inventaire = {
    "stylos":24,
    "cahiers":15,
    "gommes":10
}
#Le dict

print("Nombre de cahier :",inventaire["cahiers"])
#Affiche le # de cahier

inventaire["marqueur"] = 18
#Ajoute un cles (Marqueur) et son valeur (18)

inventaire["stylos"] = 30
#Modifie le # de stylos

del inventaire["gommes"]
#Enleve gommes

totale = 0
for produit, quantiter in inventaire.items():
    print(f"Produit : {produit} | Quantite : {quantiter}")
    #Affiche les produit et le stocke.
    totale += quantiter
    #Calcule de # totale d'article.
print(f"Total : {totale}")

