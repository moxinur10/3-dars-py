class Dasturchi:
    def __init__(self, ism, til, tajriba):
        self.ism = ism
        self.til = til
        self.tajriba = tajriba

    def taqdimot(self):
        print(f"Men {self.ism}, {self.til} dasturchisi, {self.tajriba} yillik tajribam bor")

    def ish_haqqi(self):
        oylik = self.tajriba * 500
        if oylik > 5000:
            oylik = 5000
        print(f"Oylik ish haqqingiz: {oylik}$")

d = Dasturchi("Ali", "python", 3)
d.taqdimot()
d.ish_haqqi()
