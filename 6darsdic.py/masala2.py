products = {
    "Olma": 12000,
    "Banan": 18000,
    "Anor": 25000
}

product = input ("kerakli maxsulotni kiriting: ")

if product in products.keys():
    print (f"{product} narxi: {products[product]} so'm")
else:
    print ("bunday maxsulot yo'q")