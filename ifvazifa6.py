a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))

if a <= b and a <= c:
    print(b, c)
elif b <= a and b <= c:
    print(a, c)
else:
    print(a, b)