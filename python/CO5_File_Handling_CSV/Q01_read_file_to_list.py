# Q1. Read a file line by line and store it into a list.

with open("data.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f]

print(lines)
