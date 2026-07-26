from pprint import pprint

file_name = "payton/fayllarvazifa/salom.txt"
salom = []
with open (file_name, 'r') as f:
    for line in f.readlines():
        print (line)
        