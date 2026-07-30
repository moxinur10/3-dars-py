import random

minimal = 0
maksimal = 100
count = 0
while True:
    try:
        taxmin = random.randint(minimal, maksimal)
        count += 1
        print(f"Siz o'ylagan son: {taxmin}")
        natija = input("To'g'rimi? (>, <, =): ")
        if natija == ">":
            minimal = taxmin + 1
        elif natija == "<":
            maksimal = taxmin - 1
        else:
            print(f"{count} ta urinishda topdim🎉")
            break
    except:
        print("Siz aldadingiz!")
        break