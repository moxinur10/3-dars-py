sonlar = [-4, 2, -1, 6, 3, 8]

natija = list(filter(lambda x: x > 0 and x % 2 == 0, sonlar))
print (natija)