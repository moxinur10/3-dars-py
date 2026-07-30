class Transport:
    def __init__(self,nomi,tezlik):
        self.nomi = nomi
        self.tezlik = tezlik

    def harakat(self):
        print(f"Shu {self.nomi} transport mana shu {self.tezlik}km/h tezlik bilan harakatlanmoqda")



class Velosiped(Transport):
    def __init__(self, nomi, tezlik,ism):
        super().__init__(nomi, tezlik)
        self.ism = ism

    def harakat(self):
        super().harakat()
        print(f"{self.ism} mana shu ismli shaxs velik boshqaryabdi")



class Avtomobil(Transport):
    def __init__(self, nomi, tezlik,ism):
        super().__init__(nomi, tezlik)
        self.ism = ism

    def harakat(self):
        super().harakat()
        print(f"{self.ism} mana shu ismli shaxs avtoulov boshqaryabdi")


v1= Velosiped("velosiped",20,"Ismsz")
a1 = Avtomobil("Malibu",100,"Ismli")
v1.harakat()
a1.harakat()