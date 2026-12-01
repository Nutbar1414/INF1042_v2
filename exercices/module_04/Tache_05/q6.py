matchs = (
("Tigres", "Lynx", 25, 18),
("Aigles", "Panthères", 22, 25),
("Tigres", "Panthères", 25, 23),
("Lynx", "Aigles", 19, 25),
("Tigres", "Aigles", 21, 25),
("Lynx", "Panthères", 25, 20)
)

for equipe_1, equipe_2, score_1, score_2 in matchs:
    if score_1 > score_2:
        gagnant = equipe_1
        perdant = equipe_2

        print(f"{gagnant} vs {perdant}. {gagnant} gagne avec {score_1} a {score_2}.")

    elif score_1 < score_2:
        gagnant = equipe_2
        perdant = equipe_1

        print(f"{perdant} vs {gagnant}. {gagnant} gagne avec {score_2} a {score_1}.")

    else:
        gagnant = equipe_1
        perdant = equipe_2

        print(f"{perdant} vs {gagnant}. Égalité avec {score_2} a {score_1}.")

#YIPPEEEEEEEEEEEEEEEEEEEEEEEEEEEEE

