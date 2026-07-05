n = int(input("n = "))
sonlar = []

for i in range(1, n + 1):
    son = int(input(f"{i} - son = "))
    sonlar.append(son)

x = int(input("Son kiriting: "))

bor = False

for son in sonlar:
    if son == x:
        bor = True
        break

if bor:
    print("bor")
else:
    print("yo'q")