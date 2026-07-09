natija = {}

for i in range(5):
    ism = input("ism kiriting: ")
    natija[ism] = natija.get(ism, 0) + 1

print(natija)