class Hayvon:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh

    def info(self):
        print(f"Ism: {self.ism}")
        print(f"Yosh: {self.yosh}")

class It(Hayvon):
    def vovulla(self):
        print("Vov vov😂")

class Mushuk(Hayvon):
    def myovla(self):
        print("Miyov miyov😅")

it = It("Lisa", 1)
mushuk = Mushuk("Ismsz", 3)

mushuk.info()
it.vovulla()