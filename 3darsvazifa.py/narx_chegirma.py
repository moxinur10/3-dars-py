def narx_chegirma (narx, foiz):
    yangi_narx = narx - (narx * foiz / 100)
    return yangi_narx

print (narx_chegirma (100000, 20))