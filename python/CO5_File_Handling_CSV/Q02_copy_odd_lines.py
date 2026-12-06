# Q2. Copy odd-numbered lines from one file to another.

with open("source.txt", "r", encoding="utf-8") as fin, \\
     open("dest.txt", "w", encoding="utf-8") as fout:
    for i, line in enumerate(fin, start=1):
        if i % 2 != 0:
            fout.write(line)

print("Odd lines copied to dest.txt")
