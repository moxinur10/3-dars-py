from functools import reduce
sonlar = [1, 2, 3, 4, 5]

eng_katta = reduce (lambda a, b: a if a > b else b, sonlar)
print (eng_katta)