n = int (input("n = "))
sonlar = []
sum = 0
for i in range (n):
    son = int(input(f"{i + 1} - sonni kiriting: "))
    sonlar.append(son)
for son in sonlar:
    print(son)
    sum += son
print ("orta_arifmetik: ", sum / n)