élèves =[{
    "nom": "Ava",
    "niveau": 12,
    "activites": ["programmation", "robotique", "mathématiques"]
},
{
    "nom": "Sam",
    "niveau": 9,
    "activites": ["art", "robotique", "chimie"]
},
{
    "nom": "Alexander",
    "niveau": 11,
    "activites": ["design", "construction", "fonction"]
},
{
    "nom": "Cooper",
    "niveau": 12,
    "activites": ["physique", "chimie", "mathématiques"]
}]
#Un liste tres longue

for eleve in élèves:
    print(eleve["nom"])
    #Affiche les eleves.
    if eleve["niveau"] == 12:
        print(f"{eleve["nom"]} est dans {eleve["niveau"]}e")
    #Affiche les élèves dans 12e annés.
participation_robo = 0
list_act = []
for eleve in élèves:
    for activites in eleve["activites"]:
        list_act.append(activites)
        if activites == "robotique":
            participation_robo += 1
            #Cree un liste des activites et compte combien de personne participe a la robotique.

ensemble_act = set(list_act)
print(f"les activites sont : {ensemble_act}")
#Affiche tout les activites unique.

print(f"Le nombre de personne dans robotique est {participation_robo}")
#Affiche le nombre de personne qui participe a la robotique. Yippie