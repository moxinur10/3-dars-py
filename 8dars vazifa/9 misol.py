from functools import reduce
sonlar = [10, 20, 30, 40]

ortacha = reduce (lambda a, b: a + b, sonlar)

print (ortacha / len(sonlar))