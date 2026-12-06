# Q5. Display the multiplication pyramid for N rows.

n = int(input("Enter N: "))

for i in range(1, n + 1):
    row = [str(i * j) for j in range(1, i + 1)]
    print(" ".join(row))
