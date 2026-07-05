tp = (4, 3, 5, 6, 7)
x = int (input("sonni kiriting: "))

bor = False

for son in tp:
    if son == x:
        bor = True
        break

if bor:
    print("bor")
else:
    print("yo'q")