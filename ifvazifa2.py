a = int(input("a = "))
b = int(input("a = "))

if a != b:
    max = max(a, b)
    a = max
    b = max
else:
    a = 0
    b = 0

print("a =", a)
print("b =", b)