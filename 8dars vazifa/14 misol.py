from functools import reduce
sonlar = [1, 2, 3, 4, 5, 6]

juft = filter(lambda x: x % 2 == 0, sonlar)

natija = reduce(lambda x, y: x + y, juft)

print(natija)