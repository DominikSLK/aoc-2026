seed = ""
start = 0
length = 0

with open("input.txt", "r", encoding="utf-8") as f:
    for i in f.readlines():
        i = i.strip()
        if "Seed:" in i:
            seed = i.split("Seed: ")[1]
        elif "Password start:" in i:
            start = int(i.split("Password start: ")[1])
        elif "Password length:" in i:
            length = int(i.split("Password length: ")[1])

c = 0
while len(seed) < start + length:
    seed += seed[c:c+c+1][::-1]
    c += 1

print(seed[start-1:start+length-1])