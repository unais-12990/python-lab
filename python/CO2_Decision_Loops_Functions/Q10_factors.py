# Q10. Generate all factors of a number.

n = int(input("Enter a number: "))

if n > 0:
    factors = [i for i in range(1, n + 1) if n % i == 0]
    print("Factors:", factors)
else:
    print("Enter a positive integer.")
