# Q4. Four-digit numbers in a range whose digits are all even and which are perfect squares.

low = int(input("Enter lower range: "))
high = int(input("Enter upper range: "))
result = []

for num in range(max(low, 1000), min(high, 9999) + 1):
    root = int(num ** 0.5)
    if root * root == num and all(int(digit) % 2 == 0 for digit in str(num)):
        result.append(num)

print(result)
