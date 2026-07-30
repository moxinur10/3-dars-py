class SSD:
    def __init__(self, nomi, hajmi):
        self.nomi = nomi
        self.hajmi = hajmi

    def __add__(self, other):
        assert isinstance(other, SSD), ValueError("Faqat SSD larni qo'shsa bo;ladi")
        self.hajmi += other.hajmi
        self.nomi = other.nomi
        return self

    def __eq__(self, value):
        if isinstance(value, SSD):
            return self.hajmi == value.hajmi
        
        return self.hajmi == value

    def __len__(self):
        return self.hajmi

    def __str__(self):
        return f"{self.nomi} {self.hajmi} GB"
    
ssd1 = SSD("sotvoldihoji's ssd", 1024)
ssd2 = SSD("muhammadaziz's ssd", 512)

print(ssd2 == 1024)
print(ssd1 == 1024)
print(ssd1 == ssd2)
print(len(ssd1))