solde = 250.00

try:
    retrait = float(input("Quelle montant de retrait veux-tu? :"))
    if retrait <= 0:
        raise ValueError("Le retrait doit etre positif.")
    if retrait > solde:
        raise ValueError("Fonds insufissant.")
except ValueError:
    print("Erreur : doit etre un nombre.")
else:
    solde_2 = solde - retrait
    print(f"Nouveaux montant est {solde_2}$")
finally:
    print("Fin du transaction.")
