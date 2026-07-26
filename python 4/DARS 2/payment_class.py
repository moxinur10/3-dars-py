class Payment:
    def __init__(self, amount):
        self.amount = amount

    def process(self):
        print(f"{self.amount} miqdorida to;lov amalga oshmoqda")


class CardPayment(Payment):
    def __init__(self, amount, card_number):
        super().__init__(amount)
        self.card_number = card_number

    def process(self):
        print(f"{self.amount} karta orqali to'lanmoqda")
        print(f"Karta: {self.card_number[:4]+'*'*8+self.card_number[-4:]}")


class CryptoPayment(Payment):
    def __init__(self, amount, wallet):
        super().__init__(amount)
        self.wallet = wallet

    def process(self):
        print(f"{self.amount} kripo orqali to'lanmoqda")
        print(f"Wallet: {self.wallet}")

muhammadaziz = CardPayment(200, "860034546789")
muhammadaziz.process()
muhammadaziz1 = CryptoPayment(200, "0xA12345")
muhammadaziz1.process()
