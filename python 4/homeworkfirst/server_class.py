class Server:
    def __init__(self, nomi, ram, disk):
        self.nomi = nomi
        self.ram = ram
        self.disk = disk

    def texnik_malumot(self):
        print(f"Nomi: {self.nomi}")
        print(f"Ram: {self.ram} GB")
        print(f"Disk: {self.disk} TB")

    def saralash(self, fayl_hajmi):
        if fayl_hajmi / 1024 > self.disk:
            print("Joy yetarli emas!")
        else:
            print(f"Joy yetarli {fayl_hajmi} GB")

s = Server("MainServer", 64, 2)
s.texnik_malumot()
s.saralash(1500)
