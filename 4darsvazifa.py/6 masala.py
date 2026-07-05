n = int (input ("n = "))
sonlar = []

for i in range(1, n + 1):
    son = int (input (f"{i} - son = "))
    sonlar.append(son)

for i in range (n - 1, - 1, - 1):
    print (sonlar[i])