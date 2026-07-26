try:
    parol = input("parol kiriting: ")

    if len(parol) < 6:
        raise Exception("parol 6 belgidan qisqa!")

    print("parol qabul qilindi.")

except Exception as xato:
    print(xato)