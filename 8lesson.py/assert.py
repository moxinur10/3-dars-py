def calculator (a, b):
    assert type(a) in [int, float], "faqat butun sonlar kerak"
    assert type(b) in [int, float], "faqat butun sonlar kerak"
    assert b != 0, "2 - son 0 bo'lmasligi kerak"

    return a / b
print (calculator(10.5, "9"))