a = {}
b = {}
c = {}
l = 0

with open("input.txt", "r", encoding="utf-8") as f:
    for i in f.readlines():
        l += 1
        i = i.strip()
        if "is at" in i:
            a[i.split(" is at ")[0]] = (int(i.split(" is at ")[1].split(",")[0]), int(i.split(" is at ")[1].split(",")[1]))
        elif "is" in i and "from" in i:
            b[i.split(" is ")[0]] = {"from": i.split(" is ")[1].split(" from ")[1], "coords": (int(i.split(" is ")[1].split(" from ")[0].split(",")[0]), int(i.split(" is ")[1].split(" from ")[0].split(",")[1]))}
        elif "is between" in i:
            c[i.split(" is between ")[0]] = {"p1": i.split(" is between ")[1].split(" and ")[0], "p2": i.split(" is between ")[1].split(" and ")[1]}

def hmm():
    for k, v in b.items():
        try:
            a[k] = (a[v["from"]][0]+v["coords"][0], a[v["from"]][1]+v["coords"][1])
        except:
            ...

    for k, v in c.items():
        try:
            a[k] = ((a[v["p1"]][0] + a[v["p2"]][0]) // 2, (a[v["p1"]][1] + a[v["p2"]][1]) // 2)
        except:
            ...

for i in range(l):
    hmm()

print(str(a["SHOVEL"]).replace("(", "").replace(")", "").replace(" ", ""))