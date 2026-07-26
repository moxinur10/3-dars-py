import random 

sum = 0

for i in range(5):
    son = random.randint(1, 100)
    print(son)
    sum += son
print ("yigindi: ", sum)