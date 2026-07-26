sonlar = []

while len(sonlar) < 3:
    try:
        son = int(input("son kiriting: "))
        sonlar.append(son)
    except ValueError:
        print("xato son kiriting!")

print(sonlar)