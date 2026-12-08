file = open("input.txt")
l = file.read().strip()
print(l)

toNum = {
    "r":0,
    "o":5,
    "y":4,
    "g":3,
    "b":2,
    "v":1,
}

quants = [0] * 6
# Start on red
quants[0] = 1

for c in l:
    quants[toNum[c]] += 1

d = 0
for q in quants :
    d += max(0, q-1) * 6 

add = 5
for q in quants[1:] :
    if q != 0:
        d += add
        add = 5
    else:
        add -=1

print(d)
