def juft_sonlar (*sonlar):
    count = 0

    for son in sonlar:
        if son % 2 == 0:
            count += 1
    return count

print (juft_sonlar(7, 8 ,4, 9))