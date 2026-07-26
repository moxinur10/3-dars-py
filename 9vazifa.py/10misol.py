from datetime import datetime

day = datetime.now().weekday()

if day == 0:
    print ("bugun dushanba, dam olish vaqti emas!")
elif day == 5:
    print ("Bugun shanba, dam oling!")
elif day == 6:
    print ("bugun yakshanba, dam oling!")
else:
    print ("ish kuni")