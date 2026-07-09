from functools import reduce

sonlar = [3, 5, 4, 31, 6]

yigindi = reduce (lambda a, b: a + b, sonlar)
katta = reduce (lambda a, b: a if a > b else b, sonlar)
print (yigindi, katta)