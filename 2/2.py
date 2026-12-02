import itertools

with open("input.txt", "r", encoding="utf-8") as f:
    b = f.read().strip()

totals = []

c = []
for i in "roygbv":
    c.append(b.count(i) * i)
p = list(itertools.permutations(c))
for i in p:
    ii = ""
    for j in i:
        ii += j
    
    total = 0
    a = "roygbv" * len(b)

    for j in ii:
        aa = a.find(j, 1)
        a = a[aa:]
        total += aa

    totals.append(total)

print(max(totals))