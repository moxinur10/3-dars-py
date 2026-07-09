# sonlar = [2, 3, 4]

# natija = {}

# for son in sonlar:
#     natija.append (son ** 3)
sonlar = [1, 2, 3]
yangi_sonlar = list(map(lambda x: x**3, sonlar))

print (yangi_sonlar)