class Book:
    def __init__(self, nomi, muallifi):
        self.nomi = nomi
        self.muallifi = muallifi

book1 = Book("Binafsha Shulasi", "Usoma Muslim")
book2 = Book("Alkimyogar", "Paulo")

print(book1.nomi, book1.muallifi)