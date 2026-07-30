class Shakl:
    def __init__(self, rang):
        self.rang = rang

    def yuza(self):
        return 0

class Kvadrat(Shakl):
    def __init__(self, rang, tomon):
        super().__init__(rang)
        self.tomon = tomon

    def yuza(self):
        return self.tomon ** 2

class Aylana(Shakl):
    def __init__(self, rang, radius):
        super().__init__(rang)
        self.radius = radius

    def yuza(self):
        return 3.14 *self.radius ** 2
    
class Uchburchak(Shakl):
    def __init__(self, rang, balandlik, asos):
        super().__init__(rang)
        self.balandlik = balandlik
        self.asos = asos

    def yuza(self):
        return (self.asos * self.balandlik) / 2
    
k = Kvadrat("qizil", 4)
a = Aylana("seriy", 6)
u = Uchburchak("pushti", 5, 8)

print(k.rang, k.yuza())
print(a.rang, a.yuza())
print(u.rang, u.yuza())