n = int (input ("n = "))
sonlar = []

for i in range(1, n + 1):
    son = int (input (f"{i} - son = "))
    sonlar.append(son)

katta = 0

for son in sonlar:
    if son > katta:
        katta = son

print ("eng katta son: ", katta)
