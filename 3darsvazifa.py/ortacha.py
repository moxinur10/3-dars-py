def ortacha_top (royxat):
    sum = 0

    for son in royxat:
        sum += son
    return sum / len(royxat)
print (ortacha_top ([10, 20, 30, 40]))