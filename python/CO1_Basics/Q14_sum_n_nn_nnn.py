# Q14. Compute n + nn + nnn (single digit input).

n = input("Enter a single digit: ")

n1 = int(n)
n2 = int(n + n)
n3 = int(n + n + n)

print("Sum =", n1 + n2 + n3)
