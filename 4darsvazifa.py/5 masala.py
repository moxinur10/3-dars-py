n = int (input ("n = "))
sonlar = []

for i in range(1, n + 1):
    son = int (input (f"{i} - son = "))
    sonlar.append(son)

count = 0

for son in sonlar:
    if son % 2 == 0:
        count += 1

print ("juft sonlar soni: ",count)
