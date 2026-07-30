class Laptop:
    def __init__(self, brand, ram, ssd, price):
        self.brand = brand
        self.ram = ram
        self.ssd = ssd
        self.price = price

    def __str__(self):
        return f"Laptop(brand = {self.brand}, ram = {self.ram}GB, ssd = {self.ssd}GB, price = ${self.price} )"
    
    def __getattr__(self, name):
        assert name in ["brand", "ram", "ssd", "price"], AttributeError (f"Bunday atribut yo'q -> {name}")
        return self.name
    
    def __setattr__(self, name , value):
        if not name in ["brand", "ram", "ssd", "price"]:
            raise AttributeError(f"Bunday atribut yo'q -> {name}")
        super().__setattr__(name, value)


l1 = Laptop("MacBook", 16, 512, 950)
print(l1)
print(l1.brand)
l1.ssd = 256
l1.yadro = 10
print(l1.yadro)