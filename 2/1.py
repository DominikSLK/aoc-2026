with open("input.txt", "r", encoding="utf-8") as f:
    b = f.read().strip()

a = "roygbv" * len(b)

total = 0

for i in b:
    aa = a.find(i, 1)
    a = a[aa:]
    total += aa

print(total)