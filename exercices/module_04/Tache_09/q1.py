notes = [78, 85, 92, 67, 85, 74]

print("notes :",notes)
#Affiche le liste au complet, avant modification.

print(f"premier note : {notes[0]} | dernier note : {notes[-1]}")
#Affiche le premier et dernier note.

notes.insert(7,88)
#Ajoute 88(mph) (roads? where we're going we dont need roads)

notes.remove(85)
#Enleve le premier instance de 85.

print("notes :" ,notes)
#Affiche le liste au complet, apres modification.

somme = 0
for note in notes:
    somme += note
#Calcule la somme,

moyenne = somme / len(notes)
#la moyenne,

note_plus_grande = max(notes)
note_plus_petit = min(notes)
#et la nombre le plus grand/petit :D

print("somme :",somme)
print("moyenne :",moyenne)
print("plus grande :",note_plus_grande)
print("plus petit :",note_plus_petit)
#Affiche les resultats
