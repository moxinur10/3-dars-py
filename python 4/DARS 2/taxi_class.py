class Car1:
    def fuel(self):
        print(f"{self.nomi}, yoqilg'i tugamoqda!")
    
    def radar(self):
        print(f"{self.nomi}, qoida buzildi!")


class Car2(Car1):
    def __init__(self, nomi, rang, narx):
        self.nomi = nomi
        self.rang = rang
        self.narx = narx

    
class Taxi(Car2):
    def metr(self, masofa):
        print(f"Xizmat xaqqi: {masofa * 500} so'm")

        


car = Car2("Malibu", "qora", "12000$")
car.fuel()
car.radar()

taksi = Taxi ("Malibu", "qora", "12000$")
taksi.metr(2)