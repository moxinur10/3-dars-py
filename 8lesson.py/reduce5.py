from functools import reduce
sonlar = [1, 2, 3, 4] 

kopaytmasi = reduce (lambda a, b: a * b, sonlar)

print (kopaytmasi)
