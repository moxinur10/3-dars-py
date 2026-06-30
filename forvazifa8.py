a = int(input("a = "))
b = int(input("b = "))

kopaytma = 1

for int in range(a, b + 1):
    kopaytma *= int

print("kopaytma =", kopaytma)