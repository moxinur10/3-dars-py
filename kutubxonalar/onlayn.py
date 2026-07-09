def password (a):
    if len (a) < 6:
        raise ValueError ("parol kamida 6 belgi bo'lishi kerak")
    else:
        return ("parol qabul qilindi")
print (password("python"))