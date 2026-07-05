from itertools import product
from string import ascii_letters, digits, punctuation

chars = ascii_letters + digits + punctuation

for combo in product(chars, repeat=1):
    print(''.join(combo))
    