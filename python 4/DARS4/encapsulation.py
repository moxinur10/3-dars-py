import random, datetime
class HumoCard:
    def __init__(self, name):
        self.name = name #oddiy atributlar: public; _name: private; __balance: protect;
        self.number = int(f"9860{random.randint(1000_000_000_00, 9_999_999_999_99)}")
        self._year = datetime.datetime.now().year + 5
        self._month = datetime.datetime.now().month
        self.__balance = 0
        self.__transactions = []

    def str(self):
        return f"Name: {self.name}\nCard Number: {self.number}"
    
    def get_balance(self):
        return self.__balance

    def refund(self, amount):
        assert type(amount) in [int, float], "Miqdor son ko'rinishida bo'lishi shart"
        assert amount > 1000, "Kamida 1000 so'm miqdor bilan to'ldiring"
        self.__balance += amount
        transactions ={
            "type": "refund",
            "amount": amount,
            "time" : datetime.datetime.now(),
            "status": "success"
        }

    def withdrawl(self, amount, receiver = None):
        assert type(amount) in [int, float],  "Miqdor son ko'rinishida bo'lishi shart"
        assert self.__balance >= amount, "Kamida 1000 so'm miqdor bilan to'ldiring"
        self.__balance -= amount
        transactions ={
            "type": "withdrawl",
            "amount": amount,
            "time" : datetime.datetime.now(),
            "status": "success"
        }
        self.__transactions.append(transactions)
        if receiver and isinstance(receiver, HumoCard):
            receiver.refund(amount)
        return self
    
    def get_transactions(self):
        for transactions in self.__transactions:
                print(
                f"Type: {transactions['type']}\n" \
                f"Amount: {transactions['amount']}\n" \
                f"Time: {transactions['time']}\n "          
                f"status: {transactions['status']} \n\n"
            )
    
   
        

sotvoldihoji_card = HumoCard("Sotvoldihoji Adhamov")
abdulaziz_card = HumoCard("Abdulaziz Ibrohimjonov")
print(sotvoldihoji_card)
sotvoldihoji_card.refund(100000)
print(sotvoldihoji_card.get_balance())
sotvoldihoji_card.withdrawl(50000, abdulaziz_card)
print(sotvoldihoji_card.get_balance())
print(abdulaziz_card.get_balance())
sotvoldihoji_card.get_transactions()