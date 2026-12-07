try:
    age = int(input("Svp entrer votre age :"))
except ValueError:
    print("Erreur : l'âge doit être un nombre entier.")
else:
    print(f"Vous avez {age} ans.")
