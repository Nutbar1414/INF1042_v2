import random

élèves = { "Alexandre","Lorenzo","Yonas","Sebastian","Liam","Joshua","Ben","Hansel","Elisee","Verlaine","Miguel","Roman","Edwin","Alexander" }

list_eleves = list(élèves)

for nom in élèves:
    choix = random.choice(list_eleves)
    print(choix)
    list_eleves.remove(choix)