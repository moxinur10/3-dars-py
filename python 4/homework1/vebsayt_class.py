class Vebsayt:
    def __init__(self, domen, til, oylik_tashrif):
        self.domen = domen
        self.til = til
        self.oylik_tashrif = oylik_tashrif

    def info(self):
        print(f"Domen: {self.domen}")
        print(f"Til: {self.til}")
        print(f"Oylik tashrif: {self.oylik_tashrif}")

    def mashhurlik(self):
        if self.oylik_tashrif < 10000:
            daraja = "Boshlang'ich"
        elif self.oylik_tashrif <= 100000:
            daraja = "O'rta"
        else:
            daraja = "Mashhur"    
        print(f"{self.domen} — {daraja} sayt")


v = Vebsayt("uzum.uz", "React", 250000)
v.info()
v.mashhurlik()
