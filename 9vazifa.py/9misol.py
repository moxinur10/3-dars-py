import math
import random

sum = 0
for i in range(10):
    son = random.randint(1, 100)
    print (son)
    sum += son
ortacha = sum / 10
print ("ortacha: ", math.floor(ortacha))