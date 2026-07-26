import random

son = random.randint(1, 100)

for i in range(1, 6):
    taxmin = int(input("Son kiriting: "))

    if taxmin == son:
        print("Tabriklaymiz!", i, "ta urinishda topdingiz!")
        break
    elif taxmin > son:
        print("Kichikroq!")
    else:
        print("Kattaroq!")
else:
    print("imkoniyat tugadi. son", son, "edi.")