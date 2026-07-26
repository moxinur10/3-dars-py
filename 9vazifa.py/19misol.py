try:
    yosh = int(input("yoshni kiriting: "))
    if yosh < 0 or yosh > 120:
        raise Exception ("notogri yosh!")
    print ("yosh: ", yosh)
except Exception as xato:
    print (xato)
finally:
    print ("tekshiruv tugadi")