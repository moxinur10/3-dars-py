a = int(input("a = "))
b = int(input("b = "))

if a != b:
    y = a + b
    a = y
    b = y
else:
    a = 0
    b = 0

print("a =", a)
print("b =", b)