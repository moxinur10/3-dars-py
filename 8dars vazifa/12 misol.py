from functools import reduce
sonlar = [1, 2, 3, 4]

natija = reduce (lambda a, b: a + b, sonlar)
print(natija ** 2)
