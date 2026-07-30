class Kasblar:
    _maosh = None
    ish_soati = None
    __lavozim = "Yo'q"

class Dasturchi(Kasblar):
    def __init__(self, tur):
        self.tur = tur
        self._maosh = 1000

    def __str__(self):
        return f"Dasturchi turi: {self.tur}, Lavozimi: {self.__lavozim}, Maoshi: {self>_maosh}"

dasturchi1 = Dasturchi("Frontend")
print(dasturchi1)