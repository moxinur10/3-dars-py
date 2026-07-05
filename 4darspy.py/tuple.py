n = int (input ("n = "))
sonlar = []
for i in range (n):
    son = int(input(f"{i + 1} - son "))
    sonlar.append(son)

sonlar_tuple = tuple (sonlar)

for i in range (n - 1):
    if sonlar_tuple[i] + sonlar_tuple[i + 1] == 0:
        print (sonlar_tuple[i], sonlar_tuple[i + 1])