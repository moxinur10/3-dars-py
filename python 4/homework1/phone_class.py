class Telefon:
    def __init__(self, model, xotira, batareya):
        self.model = model
        self.xotira = xotira
        self.batareya = batareya



    def info(self):
        print(f"model:{self.model}")
        print(f"xotira:{self.xotira} GB")
        print(f"batareya:{self.batareya} mAh")
    

    def zaryad_etarlimi(self, soat):
        time = soat * 200
        if self.batareya >= time:
            print("zaryad yetarli")
        else:
            print("zaryad yetarli emas!") 

phone = Telefon("iPhone 15", 256, 3200)
phone.info()
phone.zaryad_etarlimi(25)   
    

         