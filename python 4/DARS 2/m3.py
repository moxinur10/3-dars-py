import time

class Suzuvchi:
    def suzish(self):
        print("suzish")


class Velosipedchi:
    def velosipedchi_minish(self):
        print("velosiped minish")


class Yuguruvchi:
    def yugurish(self):
        print("yugurish")


class Triatlonchi(Suzuvchi, Yuguruvchi, Velosipedchi):
    def __init__(self, ism, davlat):
        self.ism = ism
        self.davlat = davlat

    def musobaqa(self):
        self.suzish()
        time.sleep(1)
        self.yugurish()
        time.sleep(1)
        self.velosipedchi_minish()


t1 = Triatlonchi("Eshmat", "Uzbekistan")
t1.musobaqa()   

