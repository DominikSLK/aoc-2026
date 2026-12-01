a = {}

with open("input.txt") as f:
    for i in f.readlines():
        try:
            a[int(i.strip())] += 1
        except:
            a[int(i.strip())] = 1

p1 = sorted(a.items(), key=lambda x: x[1], reverse=True)
p2 = sorted(a.items(), key=lambda x: x[1])
print(p1[0][0] * p1[1][0] * p1[2][0])
print(p2[0][0] * p2[1][0] * p2[2][0])