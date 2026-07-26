class Qurilma:
    def __init__(self, nomi, narxi):
        self.nomi = nomi 
        self.narxi = narxi
    
    def info(self):
        print(f"Nomi: {self.nomi}  Narxi: {self.narxi}")


class Smartfon(Qurilma):
    def __init__(self, nomi, narxi, xotira):
        super().__init__(nomi, narxi)
        self.xotira = xotira

    def info(self):
        print(f"Nomi: {self.nomi}  Narxi: {self.narxi}  Xotirasi: {self.xotira}")
    def chegirma(self, foiz):
        print(f"Chegirmadagi narxi: {self.narxi*(1 - foiz / 100)}")

samsung= Smartfon("Samsung S25 Ultra", 1500, 512)
samsung.info()
samsung.chegirma(20)