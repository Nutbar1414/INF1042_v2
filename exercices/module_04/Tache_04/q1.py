notes = [12, 15, 9, 18, 15, 12]

x = 0
y = 1
z = 0

for note in notes:
    x += note

moyenne = x/len(notes)
print(f"Le moyenne des notes est {moyenne}")

nombre_12 = notes.count(12)
nombre_15 = notes.count(15)
nombre_9 = notes.count(9)
nombre_18 = notes.count(18)

print(f"12 : {nombre_12}")
print(f"15 : {nombre_15}")
print(f"9 : {nombre_9}")
print(f"18 : {nombre_18}")