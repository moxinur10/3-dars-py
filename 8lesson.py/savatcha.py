from functools import reduce

savatcha = [
    {
        "nomi": "non",
        "narxi": 5000,
        "soni": 4
    },

    {
        "nomi": "atom odatlari",
        "narxi": 65000,
        "soni": 1
    },
]

def summa (a, mahsulot):
    return a + mahsulot['narxi'] * mahsulot['soni']

jami_summa = reduce (

                lambda a, mahsulot: a + mahsulot['narxi'] * mahsulot['soni'], savatcha, 0
                
)    
print (jami_summa)