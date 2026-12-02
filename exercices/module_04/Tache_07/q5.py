mots =["chat","chien","oiseau","chien","chat"]

dict_animale = {}

chat_valeur = 0
chien_valeur = 0
oiseau_valeur = 0

for animale in mots:
    if animale == "chat":
        chat_valeur += 1

    elif animale == "chien":
        chien_valeur += 1

    elif animale == "oiseau":
        oiseau_valeur += 1

dict_animale.update({"chat":chat_valeur, "chien":chien_valeur, "oiseau":oiseau_valeur})

print(dict_animale)
