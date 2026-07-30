class Xodim:
    def __init__(self, ism, maosh):
        self.ism = ism
        self.maosh = maosh

    def info(self):
        print(f"Ism: {self.ism}")
        print(f"Maoshi: {self.maosh}")

    def bonus(self):
        return self.maosh * 0.10

class Dasturchi(Xodim):
    def __init__(self, ism, maosh, tili):
        super().__init__(ism, maosh)
        self.tili = tili

    def info(self):
        super().info()
        print(f"Dasturlash tili: {self.tili}")

    def bonus(self):
        return self.maosh *0.20

class Dizayner(Xodim):
    def __init__(self, ism, maosh, dastur):
        super().__init__(ism, maosh)
        self.dastur = dastur

    def info(self):
        super().info()
        print(f"Dastur: {self.dastur}")

    def bonus(self):
        return self.maosh *0.15

class Menejer(Xodim):
    def __init__(self, ism, maosh, bolim):
        super().__init__(ism, maosh)
        self.bolim = bolim

    def info(self):
        super().info()
        print(f"Bolimi: {self.bolim}")

    def bonus(self):
        return self.maosh + 500

xodim1 = Dasturchi("vali", 50000, "JvaScript")
xodim2 = Dizayner("Ali", 40000, "Photoshop")
xodim3 = Menejer("Sardor", 60000, "Mexmonxona")

xodimlar = [xodim1, xodim2, xodim3]
for i in xodimlar:
    i.info()
    print("bonus ",i.bonus())


