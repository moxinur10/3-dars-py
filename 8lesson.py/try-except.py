try:
    son = int(input("son: "))
    print(son**2)
except (ZeroDivisionError, ValueError):
    print ("qiymatlar noto'g'ri")
except Exception as e:
    print (f"xatolik: {e}")
else:
    print ("hammasi ok")
finally:
    print ("dastur tugadi")