try:
    a = int(input("1 son: "))
    b = int(input("2 son: "))
    print ("natija", a / b)
except ZeroDivisionError:
    print ("nolga bolib bolmaydi!")
except ValueError:
    print ("son kiriting")