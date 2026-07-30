from abc import ABC, abstractmethod

class Phone(ABC):
    @abstractmethod
    def sound(self):
        pass

    @abstractmethod
    def call(self):
        pass

class iPhone(Phone):
    def __init__(self, name):
        self.name = name

    def sound(self):
        pass
    def call(self):
        pass
    @staticmethod
    def emoji():
        print("😶")

iphone1 = iPhone("Abdulaziz")
iphone1.emoji()