acc = 2026

with open("input.txt", "r", encoding="utf-8") as f:
    for i in f.readlines():
        i = i.strip()
        exec(i + " else acc + 0" if "if" in i else i)

print(acc)