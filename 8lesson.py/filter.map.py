sonlar = [1, 2, 3, 4]

juft = list (filter(lambda x: x % 2 == 0, sonlar))
kv = list (map(lambda x: x ** 2, juft))

print ( kv)