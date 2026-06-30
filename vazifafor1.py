a = int (input("a ni kiriting: "))
b = int (input("b ni kiriting: "))

if  a != b:
    s = a + b
    a = s
    b = s
else:
    a = 0
    b = 0
print ("a = ", a)
print ("b = ", b)