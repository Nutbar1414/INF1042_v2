l  =[3, -1, 4, -2, 0, 5, -9]
l_pos =[]
l_neg =[]

x = 0

for valeurs in l:
    y = l[x]
    if valeurs >= 0:
        l_pos.append(y)
    if valeurs < 0:
        l_neg.append(y)
    x += 1
print(l_pos)
print(l_neg)

