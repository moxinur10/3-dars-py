import json
import pprint

file = "PAYTON/JSON fayllar/data.json"

# jsondan oqish
with open(file, 'r') as f:
con = json.load(f)
print (contact)

talabalar = [
    {"ism": "ali", "baho": 90},
    {"ism": "vali", "baho": 85},
    {"ism": "zara", "baho": 95}
]

# jsonga yozish
with open ("talabalar.json", "w") as f:
    json.dump(talabalar, f, indent = 4)