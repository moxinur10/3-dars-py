class Book:
    def __init__(self, nomi, muallifi = None, sahifalar_soni = 0):
        self.nomi = nomi
        self.muallifi = muallifi
        self.sahifalar_soni = sahifalar_soni

    def oqildi(self):
        return f"{self.nomi} kitobi o'qib bo'lindi"
    
    def hajm(self):
        if self.sahifalar_soni > 250:
            print("Katta kitob")
        else:
            ("kichik kitob")

book1 = Book("Ikki eshik orasi", "O'tkir Hoshimov", 300)

print(book1.oqildi())