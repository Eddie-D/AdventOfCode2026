from collections import OrderedDict
from operator import itemgetter
from math import prod

file = open("input.txt")
occurences = OrderedDict()

for l in file :
    i = int(l)
    if i in occurences :
        occurences[i] += 1
    else :
        occurences[i] = 1

# Swap reverse to false for part 2
best = sorted(occurences.items(), key=itemgetter(1), reverse=True)[:3]
print(f"Best: {best}")
print(f"Product: {prod(map(lambda x: x[0], best))}")

