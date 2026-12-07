try:
    note_1 = float(input("Entrer un note (entre 0 et 100) :"))
    note_2 = float(input("Entrer un note :"))
except ValueError:
    pass
else:
    if note_1 < 0 or note_2 < 0:
        raise ValueError("Erreur : la note doit être entre 0 et 100.")
    if note_1 > 100 or note_2 > 100:
        raise ValueError("Erreur : la note doit être entre 0 et 100.")

    moyenne = (note_1 + note_2) / 2
    print(f"Le moyenne est {moyenne}.")
finally:
    print("Fin du programme")