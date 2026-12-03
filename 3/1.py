a = []

with open("input.txt", "r", encoding="utf-8") as f:
    for i in f.readlines():
        i = i.strip()
        a.append(list(i))

def square_count(i, j):
    t = 0
    for k in range(1, len(a)):
        try:
            if a[i+k][j] == "#" and a[i][j+k] == "#" and a[i+k][j+k] == "#":
                #print([i+k, j], [i, j+k], [i+k, j+k])
                t += 1
        except:
            pass
    return t

total = 0

for i in range(len(a)):
    for j in range(len(a[i])):
        if a[i][j] == "#":
            s = square_count(i, j)
            total += s

print(total)