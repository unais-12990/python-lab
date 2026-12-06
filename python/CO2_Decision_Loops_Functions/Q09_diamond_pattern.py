# Q9. Construct the pattern using nested loops (manual's example forms an increasing and decreasing star pattern).

n = 5

for i in range(1, n + 1):
    print("*" * i)

for i in range(n - 1, 0, -1):
    print("*" * i)
