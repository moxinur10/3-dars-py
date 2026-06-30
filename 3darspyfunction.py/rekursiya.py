def factorial (son):
    factorial = 1
    for i in range (1, son + 1):
        factorial *= i
    return factorial

def r_factorial (son):
    if son == 1:
        return 1
    return son * r_factorial(son - 1)
son = int (input("son: "))
print (f"{son} != {r_factorial(son)}")