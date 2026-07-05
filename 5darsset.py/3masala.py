entered = {
"Ali", "Vali", "Hasan",
"Aziz", "Diyor", "Jasur"
}
left = {
"Hasan", "Aziz",
"Diyor", "Kamol", "Asad"
}

a = entered.intersection(left)
print (a)

b = entered.difference(left)
print (b)

c = left.difference(entered)
print (c)

d = left.union(entered)
print (d)

e = entered.symmetric_difference(left)
print (e)