n = int (input ("n = "))
sonlar = []

for i in range(1, n + 1):
    son = int (input (f"{i} - son = "))
    sonlar.append(son)


 #print ("Manfiy sonlar: ")
for son in sonlar:
    if son < 0:
        print (son)

print ("Manfiy sonlar: ")
 
