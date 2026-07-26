sonlar = [10, 20, 30, 40, 50]

try:
    index = int(input("indeks kiriting: "))
    print (sonlar[index])

except IndexError:
    print ("bunday indeks yo'q")
except ValueError:
    print ("son kiriting: ")