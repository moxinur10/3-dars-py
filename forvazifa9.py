a = int(input("a = "))
b = int(input("b = "))

sum = 0

for int in range( a + 1, b + 1):
    sum += int ** 2

print("kvadratlar yigindisi =", sum)