n = int (input ("n = "))
sonlar = []

index = []
for i in range (0, n):
    son = int (input(f"{i} - son = "))
    sonlar.append(son)

for i in range (0, n - 1):
    if sonlar[i] < sonlar[i + 1]:
        index.append(i + 1)
print (index[::-1])