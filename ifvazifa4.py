a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))

orta = a + b + c - max(a, b, c) - min(a, b, c)
print("ortacha son:", orta)