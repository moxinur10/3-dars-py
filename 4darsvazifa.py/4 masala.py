n = int (input ("n = "))
sonlar = []

for i in range(1, n + 1):
    son = int (input (f"{i} - son = "))
    sonlar.append(son)

kichik = sonlar[0]

for son in sonlar:
    if son < kichik:
        kichik = son

print ("eng kichik son: ", kichik)
