savatcha = [
    {
        "nomi": "tel",
        "narxi": "500000",
        "soni": "1"
    },
    {
        "nomi": "kitob",
        "narxi": "23000",
        "soni": "1"
    }
] 

file_name = "fayllar/python/savatcha.txt"

with open (file_name, 'a') as f:
    for m in savatcha:
        f.write(m['nomi']) 
        f.write ("|||")
        f.write(str(m['narxi']))
        f.write("|||")
        f.write(str(m['soni']))
        f.write("\n")
    print ("saqlandi")