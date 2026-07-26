class Car1:

    def __init__(self, nomi, rang):
        self.nomi = nomi
        self.rang = rang

    
    def radar(self):
        print(f"{self.nomi}, qoida buzildi!")


class Car2(Car1):
    def __init__(self, ism, narx, yosh, nomi, rang):
        super().__init__(nomi, rang)
        self.yosh = yosh
        self.ism = ism
        self.narx = narx

    

car = Car2("Malibu", "qora", "12000$", "12", "seriy")
car.radar()