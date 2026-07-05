def min_max (royxat):
    minimum = royxat[0]
    maksimum = royxat[0]
    
    for son in royxat:
        if son < minimum:
            minimum = son
        if son > maksimum:
            maksimum = son

    return (minimum, maksimum)
print (min_max([5, 2, 9, 1, 7]))