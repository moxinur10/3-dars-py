

file_name = "fayllar/python/sonlar.txt"

with open (file = file_name, mode = 'r') as f:
    sonlar = f.readline()
    print (type(sonlar))
    sonlar_int = list(map(int, sonlar.split(",")))
    print (sonlar_int)
    print(sum(sonlar_int))