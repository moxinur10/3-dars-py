class Book:
    def __init__(self, nomi, muallifi):
        self.nomi = nomi
        self.muallifi = muallifi

    def __oqildi_deb_belgilash__(self):
        return f"{self.nomi} kitobi oqib bolindi"
    
    def malumot(self):
        kitoblar = []
        for kitob in kitoblar:
            kitob.malumot()
k1 = Book("Binafsha Shulasi", "Usoma Muslim")
k2 = Book("Alkimyogar", "Paulo")
k3 = Book("Ikki eshik orasi", "O'tkir Hoshimov")



book1 = Book("Binafsha Shulasi", "Usoma Muslim")
book2 = Book("Alkimyogar", "Paulo")

print(book1.nomi, book1.muallifi)
print(k1.muallifi)